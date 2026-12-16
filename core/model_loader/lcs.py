"""Calibrate and apply LCS sharpness using the loader's own VAE.

Based on the color PCA and grating method in facok/ComfyUI-LCS (MIT).
Only the final signed 2x2 edit is needed for sampling.
"""

import colorsys
import hashlib
import math
from pathlib import Path

import comfy.model_management
import comfy.utils
import folder_paths
import torch
from torch.nn import functional

from ..json_store import JsonStoreError, read_json_object, write_json_object
from ..logger import log

_SIZE = 512
_COLORS = 512
_ORIENTATIONS = 64
_BANDS = 7  # Frequencies of 1, 2, 4, ... 64 cycles per image.
_BATCH = 8


def _stimuli(batch):
    # Keep the calibration independent of the workflow seed and torch's global RNG.
    colors = [colorsys.hsv_to_rgb((i * 137.508 % 360) / 360,
                                  0.3 + 0.7 * (i * 73 % 100) / 100, 0.3 + 0.7 * (i * 47 % 100) / 100)
              for i in range(_COLORS)]
    for rgb in torch.tensor(colors, dtype=torch.float32).split(batch):
        yield rgb[:, None, None, :].expand(-1, _SIZE, _SIZE, -1).contiguous()

    rng = torch.Generator().manual_seed(42)
    angles = torch.rand(_ORIENTATIONS, generator=rng) * math.pi
    phases = torch.rand(_ORIENTATIONS, generator=rng) * 2 * math.pi
    axis = torch.linspace(-0.5, 0.5, _SIZE)
    patterns = []
    for angle, phase in zip(angles, phases, strict=True):
        projection = axis * math.cos(angle) + axis[:, None] * math.sin(angle)
        for octave in range(_BANDS):
            wave = torch.sin((math.tau * 2**octave) * projection + phase)
            patterns.append(0.5 + 0.3 * wave)
            if len(patterns) == batch:
                yield torch.stack(patterns)[..., None].expand(-1, -1, -1, 3).contiguous()
                patterns.clear()
    if patterns:
        yield torch.stack(patterns)[..., None].expand(-1, -1, -1, 3).contiguous()


def _direction(samples):
    # Remove color in raw VAE space before removing per-sample brightness.
    colors, gratings = samples[:_COLORS], samples[_COLORS:]
    center = colors.mean(0)
    color_axes = torch.linalg.svd(colors - center, full_matrices=False).Vh[:3]
    residual = gratings - ((gratings - center) @ color_axes.T) @ color_axes
    residual -= residual.mean(1, keepdim=True)
    residual -= residual.mean(0)
    axis = torch.linalg.svd(residual, full_matrices=False).Vh[0]
    # Orient the principal axis toward increasing log2 frequency.
    octaves = torch.arange(_BANDS, dtype=axis.dtype).repeat(_ORIENTATIONS)
    slope = (residual @ axis).dot(octaves - octaves.mean())
    if not torch.isfinite(slope) or slope == 0:
        raise ValueError("LCS could not measure a sharpness response from the VAE")
    if slope < 0:
        axis = -axis
    axis = axis - axis.mean()
    return axis - color_axes.T @ (color_axes @ axis)


def _calibrate(vae, channels):
    total = _COLORS + _ORIENTATIONS * _BANDS
    log.msg("LCS", f"Calibrating sharpness for this VAE ({total} images, once per VAE).")
    progress = comfy.utils.ProgressBar(total)
    # Some 3D encoders interpret a batch of stills as a single video.
    batch = 1 if vae.latent_dim == 3 and not getattr(vae, "not_video", False) else _BATCH
    samples = []
    for images in _stimuli(batch):
        comfy.model_management.throw_exception_if_processing_interrupted()
        encoded = vae.encode(images)
        if encoded.ndim == 5 and encoded.shape[2] == 1:
            encoded = encoded.squeeze(2)
        if encoded.ndim != 4 or encoded.shape[:2] != (len(images), channels):
            raise ValueError("LCS requires a VAE that encodes individual RGB images into matching spatial latents")
        height, width = encoded.shape[-2:]
        if height % 2 or width % 2:
            encoded = functional.pad(encoded, (0, width % 2, 0, height % 2), mode="replicate")
        # Each channel contributes four coordinates, one for each pixel in a 2x2 patch.
        samples.append(functional.pixel_unshuffle(encoded, 2).mean((-2, -1)).float().cpu())
        progress.update(len(images))
    return _direction(torch.cat(samples))


def _valid(vector, channels):
    return vector.shape == (channels * 4,) and bool(0 < vector.norm() <= 1.001)


def _cached_direction(vae, source, channels):
    # Use the same replacement-sensitive file identity as loader execution, including baked VAEs.
    key = hashlib.sha256(repr((source.fingerprint(), channels)).encode()).hexdigest()
    directory = Path(folder_paths.get_system_user_directory("sml2")) / "lcs"
    path = directory / f"v1-{key}.json"
    try:
        if path.is_file() and not path.is_symlink() and path.stat().st_size <= 1024 * 1024:
            values = read_json_object(path).get("direction")
            if isinstance(values, list) and all(type(x) in (float, int) for x in values):
                vector = torch.tensor(values, dtype=torch.float32)
                if _valid(vector, channels):
                    return vector
    except (OSError, JsonStoreError, OverflowError):
        log.warning("LCS", "Could not read the cached calibration. Recomputing it.")

    vector = _calibrate(vae, channels)
    if not _valid(vector, channels):
        raise ValueError("LCS could not calibrate a finite sharpness direction for this VAE")
    try:
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        write_json_object(path, {"direction": vector.tolist()}, private=True)
    except (OSError, JsonStoreError):
        log.warning("LCS", "Could not save calibration. The current model will still use it.")
    return vector


def _step_index(sigma, schedule):
    # Some solvers offset the first sigma or evaluate between scheduled steps.
    distance = (schedule.float() - sigma.flatten()[0].to(schedule.device).float()).abs()
    matches = distance <= 1e-5 + 1e-3 * schedule.abs()
    return int(torch.where(matches.any(), matches.int().argmax(), distance.argmin()))


def apply_lcs(model, vae, source, *, lcs_strength, lcs_start_step, lcs_end_step):
    """Add one post-CFG hook without replacing the model's sigma schedule."""
    if abs(lcs_strength) <= 1e-6:
        return model
    latent = model.get_model_object("latent_format")
    channels = latent.latent_channels
    if (vae is None or getattr(vae, "latent_dim", None) not in (2, 3)
            or getattr(vae, "latent_channels", None) != channels):
        raise ValueError(f"LCS requires a compatible spatial VAE with {channels} latent channels")
    tile = (_cached_direction(vae, source, channels) * lcs_strength).reshape(channels, 2, 2)

    def sharpen(args):
        denoised = args["denoised"]
        schedule = args["model_options"]["transformer_options"]["sample_sigmas"]
        # Skip the device synchronization when the whole schedule is covered.
        if (lcs_start_step or lcs_end_step < len(schedule) - 1) and not (
            lcs_start_step <= _step_index(args["sigma"], schedule) <= lcs_end_step
        ):
            return denoised
        if denoised.ndim not in (4, 5) or denoised.shape[1] != channels:
            raise ValueError("LCS needs a spatial latent matching the selected VAE")
        fmt = args["model"].latent_format
        raw = fmt.process_out(denoised)
        height, width = raw.shape[-2:]
        # Crop the last tile for odd sizes, such as a 1360px Flux2 portrait.
        delta = tile.to(raw, non_blocking=True).repeat(1, (height + 1) // 2, (width + 1) // 2)[:, :height, :width]
        if raw.ndim == 5:
            delta = delta.unsqueeze(1)
        return fmt.process_in(raw + delta).to(denoised.dtype)

    patched = model.clone()
    patched.set_model_sampler_post_cfg_function(sharpen)
    return patched
