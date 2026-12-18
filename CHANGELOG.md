# Changelog

## 2026-12-18

### Version: 1.0.24

- **Feat**
  - Bundle Moss_J1b_v4 and Moss_RedMoss_v3 with their INT8 models, external Qwen encoder, Flux2 VAE and LCS settings. J1b uses 12 steps and RedMOSS uses 15.
- **Changed files**
  - .defaults/templates/Moss_J1b_v4.json.example
  - .defaults/templates/Moss_RedMoss_v3.json.example
  - Readme/Smart_Loaders.md, pyproject.toml

## 2026-12-16

### Version: 1.0.23

- **Feat**
  - Choose LCS under Model sampling to adjust sharpness during sampling. The loader calibrates the selected VAE once and reuses the result. Presets and Smart Model Loader Settings support strength, start step and end step. No separate LCS installation is required.
- **Fix**
  - Keep loader sampler defaults separate from explicit IO values so Eclipse Nova 1.2.4 and later can use two-stage presets with the pipe seed.
- **Docs**
  - Explain the Redmoss settings and when SD3 and Flux2 empty latents give the same grid.
- **Changed files**
  - core/model_loader/configuration.py, core/model_loader/lcs.py
  - core/model_loader/native_controls.py, core/model_loader/pipe_sampler.py
  - core/model_loader/structured.py, core/model_loader_common.py
  - js/smart-model-loader-native-bindings.js, js/smart-model-loader-native-settings.js
  - js/smart-model-loader-v2-ui.js
  - py/RvConfig_SmartModelLoaderSettings.py, py/RvPipe_IO_CheckpointLoader.py
  - py/RvSampler_QwenImage21Scheduler.py
  - Readme/Smart_Loaders.md, NOTICE, pyproject.toml

### Version: 1.0.22

- **Fix**
  - Ending a touchpad pinch over a node panel no longer snaps the canvas to 1% zoom.
- **Changed files**
  - js/smart-model-loader-v2-navigation.js
  - pyproject.toml

## 2026-12-14

### Version: 1.0.21

- **Fix**
  - Turning off Recolor manually colored nodes keeps the applied theme colors. You can edit individual titles and backgrounds again, including inside subgraphs.
- **Changed files**
  - js/node-design-theme.js
  - pyproject.toml

## 2026-12-13

### Version: 1.0.20

- **Feat**
  - Bundle MiniMaxH3_REF2VA for H3 video to video. New installations and updates install the preset without overwriting an existing copy.
  - Use Apply current theme to reset custom colors on every Smart Model Loader Nova node, including nodes inside subgraphs. Selecting a theme or applying a linked Eclipse Nova theme also resets colors. Workflow loading and theme file reloads preserve manual choices.
- **Fix**
  - CivitAI and Hugging Face credentials now use private password controls with Save and Clear. Failed saves keep drafts out of ComfyUI settings. Log level and legacy format controls follow the server and recover from rejected edits.
  - Preserve damaged startup records and pause legacy imports when migration history is unreadable. Keep cleared settings and deleted templates intact.
  - Download Manager validates the entire saved queue before recovery. Failed queue commands leave jobs unchanged, and worker pickup respects cancellation. Persistent storage failures pause the worker.
  - Smart Model Loader, CLIP Loader and LoRA Stack refresh cached results when a file is replaced with one of the same size and timestamp.
  - Smart Model Loader Settings validates MiniMax H3 video and audio shifts before execution and retains the inherit option.
- **Refactor**
  - Remove unused loader utilities and consolidate resource fingerprints and queue updates.
- **Changed files**
  - .defaults/templates/MiniMaxH3_REF2VA.json.example
  - core/common.py, core/config_store.py, core/json_store.py, core/logger.py, core/migration.py
  - core/download_manager/manager.py
  - core/model_loader/lifecycle.py, core/model_loader/native_controls.py, core/model_loader/native_settings.py, core/model_loader/validation.py
  - core/model_loader_common.py, core/network_security.py, core/nunchaku_wrapper.py
  - js/node-design-theme.js, js/smart-model-loader-settings.js
  - py/RvLoader_ClipLoaderV2.py, py/RvLoader_SmartModelLoaderV2.py, py/RvTools_LoraStackV2.py
  - pyproject.toml

## 2026-12-12

### Version: 1.0.19

- **Feat**
  - Choose whether themes recolor manually colored node titles and backgrounds. Turning the option off restores those colors. Eclipse Nova can link this preference with the theme.
  - New loader nodes use the selected theme’s Loader title. Linked packs pick up title color edits from Eclipse Nova.
  - Rename the ComfyUI settings tab to Smart Model Loader Nova. Existing General and Appearance preferences carry over.
- **Changed files**
  - .defaults/config.json.example
  - core/config_store.py, core/server_endpoints.py
  - js/node-design-theme.js, js/smart-model-loader-design.js, js/smart-model-loader-settings.js
  - pyproject.toml

## 2026-12-01

### Version: 1.0.18

- **Fix**
  - Get File List reuses its CivitAI connection for version and filename lookups. When a VPN or network advertises an unreachable IP family, metadata requests try the next address sooner and keep the longer timeout available for slow connections.
- **Changed files**
  - core/download_manager/providers.py
  - core/model_loader/acquisition.py
  - pyproject.toml

## 2026-11-29

### Version: 1.0.17

- **Fix**
  - Download, hashing and verification progress now appears at every log level and fits on one terminal row. Narrow terminals show the percentage and omit the optional MiB counts. Transfers with an unknown total show the MiB received.
- **Changed files**
  - core/download_manager/manager.py
  - core/logger.py
  - pyproject.toml

## 2026-11-23

### Version: 1.0.16

- **Fix**
  - Double-click selects the word under the pointer in panel text fields. Triple-click selects the entire field, including multiline prompts.
- **Changed files**
  - js/smart-model-loader-v2-controls.js
  - js/smart-model-loader-v2-dropdown.js
  - js/smart-model-loader-v2-ui.js
  - pyproject.toml

## 2026-11-22

### Version: 1.0.15

- **Feat**
  - Bundle the Wan_Lipsync preset for WAN InfiniteTalk with editable model, text encoder, VAE and LightX2V LoRA selections.
- **Fix**
  - Open presets that specify Comfy Kitchen attention with PyTorch attention when the optional backend is unavailable. Both bundled MiniMax H3 presets can then be selected and customized.
- **Changed files**
  - .defaults/templates/Wan_Lipsync.json.example
  - core/model_loader/configuration.py
  - Readme/Smart_Loaders.md
  - pyproject.toml

## 2026-11-22

### Version: 1.0.14

- **Fix**
  - Let Download Manager finish verified downloads while ComfyUI runs prompts, including resumed transfers and explicit overwrites. Retry the install automatically if the operating system locks the destination.
- **Changed files**
  - core/download_manager/manager.py
  - core/model_loader/acquisition.py
  - Readme/Download_Manager.md
  - Readme/Model_Loader_Security.md
  - pyproject.toml

## 2026-11-19

### Version: 1.0.13

- **Fix**
  - Bound KSampler Pipe's live previews to the first image/frame and 512 pixels on the longest preview side. Preserve native Latent2RGB detail and keep sampling and progress running if a preview-only OOM occurs.
  - Preserve finer standard TAESD detail with overlapping tiles sized within the reduced preview's pixel-area budget. Retain conservative decoding for other formats, narrow images and smaller preview settings.
  - Load preview decoders lazily and release their resources before final VAE decoding, including after sampling failures or interruption.
- **Docs**
  - Explain preview-method selection and memory limits during sampling, with full-resolution final outputs.
- **Changed files**
  - core/model_loader/sampler_preview.py
  - core/model_loader/pipe_sampler.py
  - Readme/KSampler_Pipe.md
  - pyproject.toml

## 2026-11-19

### Version: 1.0.12

- **Feat**
  - Show the local finish date and time beside the completed status in the Download Manager queue.
- **Fix**
  - Add the leading zero to decimal entries in custom panels when users press Enter, press Tab or click away, including negative decimals.
  - Select the whole editable field on double-click in loader panels and their dialogs, including text, numbers, seeds and searches, so typing replaces its contents.
- **Changed files**
  - js/smart-model-loader-download-manager.js
  - js/smart-model-loader-v2-dropdown.js
  - js/smart-model-loader-v2-ui.js
  - pyproject.toml

## 2026-11-08

### Version: 1.0.11

- **Feat**
  - Bundle MiniMax H3 LipSync and TFL2VA Smart Loader presets and their matching LoRA Stack presets.
- **Fix**
  - Create and maintain the local default manifest during startup. Extract new presets once and update changed defaults only when the user copy still matches its previous bundled hash. Preserve user edits and deletions, including older installations without a manifest. Skip malformed manifest encodings without preventing Nova from loading.
  - Identify terminal and browser-console diagnostics as Smart Model Loader Nova so logs remain distinct when the original pack is also installed.
- **Refactor**
  - Remove the unused legacy widget performance, debounce, visibility and resizing utilities. Keep Advanced CLIP's custom-weight field visible and disable it when inactive, preserving values and native/subgraph connections. Keep panel wheel zoom and middle-button panning.
- **Docs**
  - Explain preset extraction, local manifest tracking and preservation of user changes.
  - Document Advanced CLIP's inactive custom-weight control and preserved subgraph inputs.
- **Changed files**
  - .defaults/templates/MiniMaxH3_LipSync.json.example
  - .defaults/templates/MiniMaxH3_TFL2VA.json.example
  - .defaults/templates/lora-stack/MiniMaxH3_LipSync.json.example
  - .defaults/templates/lora-stack/MiniMaxH3_TFL2VA.json.example
  - core/keys.py
  - core/logger.py
  - core/migration.py
  - core/model_loader/structured.py
  - js/eclipse-clip-text-encode-advanced.js
  - js/eclipse-widget-performance-utils.js
  - js/smart-model-loader-native-bindings.js
  - js/smart-model-loader-notifications.js
  - README.md
  - Readme/Smart_Loaders.md
  - Readme/Model_Loader_Security.md
  - Readme/Pipeline_Nodes.md
  - pyproject.toml

## 2026-11-01

### Version: 1.0.10

- **Feat**
  - Add Smart Model Loader Settings with native template selection and model, encoder, VAE and sampling overrides. Connect settings to the loader's optional pipe_opt and promote controls through renamed or nested subgraphs in classic canvas and Nodes 2.0.
  - Accept a separate seed node through an optional INT socket, falling back to the panel seed when disconnected. Keep latent, batch, cleanup and integrity in the panel, with a single inherit/disabled control for template or panel LoRAs.
  - Preserve template/panel inheritance and local denoise. Refresh filtered resource lists and keep inactive controls visible but disabled.
- **Docs**
  - Explain native settings connections, template precedence and subgraph controls. Tooltips clarify that inherited settings excluded from templates, such as seed and cleanup, use the loader panel.
- **Changed files**
  - core/model_loader/catalog.py
  - core/model_loader/configuration.py
  - core/model_loader/configuration_endpoints.py
  - core/model_loader/native_controls.py
  - core/model_loader/native_settings.py
  - js/smart-model-loader-catalog.js
  - js/smart-model-loader-native-bindings.js
  - js/smart-model-loader-native-settings.js
  - js/smart-model-loader-v2-queue.js
  - js/smart-model-loader-v2-state.js
  - js/smart-model-loader-v2-ui.js
  - js/smart-model-loader-v2.js
  - py/RvConfig_SmartModelLoaderSettings.py
  - py/RvLoader_SmartModelLoaderV2.py
  - README.md
  - Readme/Smart_Loaders.md
  - pyproject.toml

## 2026-10-29

### Version: 1.0.9

- **Fix**
  - Restore middle-button canvas panning and wheel zoom over node panels in classic ComfyUI and Nodes 2.0. Keep normal control clicks and native sampler image navigation intact.
  - Use verified Civitai author filenames when the model-page lookup is blocked or incomplete. Match the exact model, version, file and SHA-256 before suggesting a name; preserve manual filename overrides.
- **Chore**
  - Rename the download dialog and launchers to Download Manager Nova and align its guide.
- **Changed files**
  - core/model_loader/acquisition.py
  - js/smart-model-loader-download-manager.js
  - Readme/Download_Manager.md
  - js/smart-model-loader-v2-navigation.js
  - js/smart-model-loader-v2.js
  - pyproject.toml

## 2026-10-25

### Version: 1.0.8

- **Fix**
  - Read IO Checkpoint Loader width and height from the spatial axes of both 4D and 5D latents. Preserve connected dimensions and existing pipe settings instead of treating the frame count as image height.
- **Changed files**
  - py/RvPipe_IO_CheckpointLoader.py
  - pyproject.toml

## 2026-10-22

### Version: 1.0.7

- **Fix**
  - Preserve manually chosen widths when expanding or collapsing loader, CLIP, LoRA and sampler bars or sections. Keep automatic control heights and the sampler preview height behavior.
- **Changed files**
  - js/smart-model-loader-v2.js
  - pyproject.toml

## 2026-10-21

### Version: 1.0.6

- **Fix**
  - Use 0.1 increments for general float controls, retaining finer precision where defaults or bounds require it. Preserve saved values and value ranges.
  - Keep fractional model-sampling shifts, aspect ratios and Qwen scheduler controls at hundredth precision; align megapixel controls with their exact minimum so defaults remain valid.
- **Changed files**
  - py/RvSampler_QwenImage21Scheduler.py
  - py/RvCond_CLIPTextEncodeAdvanced.py
  - core/model_loader/configuration.py
  - core/model_loader/lora_configuration.py
  - js/smart-model-loader-v2-ui.js
  - js/smart-model-loader-v2-lora.js
  - pyproject.toml

## 2026-10-19

### Version: 1.0.5

- **Feat**
  - Add Neutral Jade, Neutral Ocean, Neutral Amethyst and Neutral Amber, pairing Neutral node backgrounds and titles with each palette's colored controls. Eclipse's Theme groups option applies matching Neutral group colors.
- **Docs**
  - Document the new variants, linked selection across the Nova packs and group appearance.
- **Changed files**
  - .defaults/themes/neutral-jade.json.example
  - .defaults/themes/neutral-ocean.json.example
  - .defaults/themes/neutral-amethyst.json.example
  - .defaults/themes/neutral-amber.json.example
  - Readme/Node_Design.md
  - README.md
  - pyproject.toml

## 2026-10-17

### Version: 1.0.4

- **Fix**
  - Keep Smart Model Loader denoise with each node when applying presets, including zero, disabled Sampler drafts and workflow restore. Preset saves omit denoise, and older stored values are ignored while other sampler settings still apply.
- **Chore**
  - Remove denoise from all 22 bundled model presets and refresh their default manifest hashes.
- **Docs**
  - Clarify which settings presets save and which remain with the node in the preset dialog and loader guides.
- **Changed files**
  - core/model_loader/configuration.py
  - js/smart-model-loader-v2-state.js
  - js/smart-model-loader-v2-ui.js
  - .defaults/.manifest.json
  - .defaults/templates/Anima_Animij_S1.json.example
  - .defaults/templates/Anima_Animij_ai.json.example
  - .defaults/templates/Flux2_Klein-9B_Fluxtrait_v2.json.example
  - .defaults/templates/Flux2_Klein-9B_Fluxtrait_v3.json.example
  - .defaults/templates/Flux2_Klein-9B_KV.json.example
  - .defaults/templates/Flux_Dev.json.example
  - .defaults/templates/Flux_Dev_Nunchaku.json.example
  - .defaults/templates/Flux_Fluxmania_Legacy_Nunchaku.json.example
  - .defaults/templates/Flux_Kontext.json.example
  - .defaults/templates/Flux_Kontext_Nunchaku.json.example
  - .defaults/templates/Flux_Kreamania.json.example
  - .defaults/templates/Illustrious_Animij_v8.json.example
  - .defaults/templates/Illustrious_UnholyDesireMix_v8.json.example
  - .defaults/templates/Krea2_Kreamania_v7d.json.example
  - .defaults/templates/Krea2_Kreamania_v8b.json.example
  - .defaults/templates/Krea2_Luc_Anime_v1.json.example
  - .defaults/templates/Krea2_MoodyMix_v8.json.example
  - .defaults/templates/Krea2_Turbo_BF16.json.example
  - .defaults/templates/NoobAI_OneObsession.json.example
  - .defaults/templates/Qwen Image 2.1_Final Cut_Int8.json.example
  - .defaults/templates/Qwen Image 2.1_Redqw21-Unlocked_v2.json.example
  - .defaults/templates/ZIT_BF16.json.example
  - README.md
  - Readme/Smart_Loaders.md
  - pyproject.toml

## 2026-10-16

### Version: 1.0.3

- **Feat**
  - Default new installations to Neutral, including the appearance selector and missing-theme display. Preserve saved theme choices during startup and default updates.
  - Ship palettes under .defaults/themes and extract each into the user-owned themes folder once. Preserve existing files, edits and deletions across restarts and changed defaults, including installations with an older migration marker.
- **Fix**
  - Recognize the renamed Nova Python module when routing loader execution and validation error notifications.
- **Chore**
  - Rename the package and Add Node menu to Smart Model Loader Nova, update repository and icon URLs, and point the bundled workflow's repository hints to Nova. Existing [SML2] node IDs, SML2 settings and smart-model-loader-v2 APIs remain unchanged.
- **Docs**
  - Update installation commands, issue links and node-guide menu paths for the Nova repository. Explain restarting ComfyUI and reloading the browser after renaming an existing checkout.
  - Document one-time theme extraction, direct palette edits and manual restoration of removed themes.
- **Changed files**
  - core/config_store.py
  - core/server_endpoints.py
  - js/node-design-theme.js
  - .defaults/config.json.example
  - Readme/Download_Manager.md
  - core/theme_defaults.py
  - core/migration.py
  - js/smart-model-loader-error-notifications.js
  - .gitignore
  - .defaults/.manifest.json
  - .defaults/themes/jade.json.example
  - .defaults/themes/neutral.json.example
  - .defaults/themes/ocean.json.example
  - .defaults/themes/amethyst.json.example
  - .defaults/themes/amber.json.example
  - .defaults/themes/custom/README.md.example
  - Readme/Node_Design.md
  - core/keys.py
  - pyproject.toml
  - workflows/SML2.json
  - README.md
  - Readme/CLIP_Loader.md
  - Readme/Component_Loaders.md
  - Readme/KSampler_Pipe.md
  - Readme/LoRA_Stack.md
  - Readme/Model_Loader_Security.md
  - Readme/Smart_Loaders.md

## 2026-10-15

### Version: 1.0.2

- **Feat**
  - Load node designs from editable JSON palettes. Add custom themes and built-in overrides through themes/custom, with a Reload themes action under SML2 → Appearance.
  - Add Amber with warm yellow-gold controls and selection glow matched to the Eclipse README tour, on an RGB 26,26,26 background.
- **Fix**
  - Apply the selected background to all SML2 nodes, replacing custom or stale workflow backgrounds in classic canvas and Nodes 2.0
- **Refactor**
  - Use theme tokens throughout panel controls, menus, preset dialogs and Download Manager.
- **Docs**
  - Explain theme creation, custom overrides, reload and background precedence.

- **Changed files**
  - core/node_designs.py
  - core/config_store.py
  - core/server_endpoints.py
  - js/node-design-theme.js
  - js/smart-model-loader-design.js
  - js/smart-model-loader-v2.css
  - js/smart-model-loader-download-manager.js
  - .defaults/config.json.example
  - themes/jade.json
  - themes/neutral.json
  - themes/ocean.json
  - themes/amethyst.json
  - themes/amber.json
  - themes/custom/README.md
  - pyproject.toml
  - Readme/Node_Design.md
  - README.md
  - Readme/Download_Manager.md

## 2026-10-12

### Version: 1.0.1

- **Feat**
  - Add Jade, Neutral, Ocean and Amethyst designs under SML2 → General → Node design. Apply the selected palette to shared controls, searchable menus, preset dialogs and Download Manager in classic canvas and Nodes 2.0.
  - Save the design in private config.json and load it on startup. Jade, Ocean and Amethyst share RGB 26,26,26 node/dialog backgrounds with different control colors. Neutral keeps RGB 58,58,58, gray controls and no glow. Preserve node title colors, custom backgrounds and workflow values, with independent settings and styling for this pack.
- **Docs**
  - Document the design presets, settings location and Download Manager appearance.

- **Changed files**
  - core/config_store.py
  - core/server_endpoints.py
  - js/smart-model-loader-design.js
  - js/smart-model-loader-settings.js
  - js/smart-model-loader-v2.css
  - js/smart-model-loader-download-manager.js
  - .defaults/config.json.example
  - pyproject.toml
  - README.md
  - Readme/Node_Design.md
  - Readme/Download_Manager.md

## 2026-10-11

### Version: 1.0.0

Initial release of ComfyUI Smart Model Loader v2, tested with ComfyUI 0.38.0.

- **Feat**
  - Introduce a compact shared Jade interface for classic canvas and Nodes 2.0. The design is adapted from DaSiWa, with dynamic controls chosen to reduce widget and layout overhead.
  - Provide option bars that collapse to compact summary headers, collapsible settings sections with consistently aligned headers, searchable file and encoder-type pickers, panels that follow the node background, and configuration reset controls. Retain selections and section state through workflow saving, cloning, Undo/Redo and subgraph navigation.
  - Add Smart Model Loader for checkpoint, UNet, GGUF and Nunchaku backends, supporting model-only loading or a complete PIPE with optional CLIP, VAE, audio VAE, LoRAs, image latents, sampler settings, model sampling and seeds.
  - Support LTX model-supplied text projections with one external Gemma encoder, an ltxv default for new combined-source selections, and projection validation before memory cleanup or model loading.
  - Include visual tours with Jade numbered callouts and exterior arrows in the Eclipse tour style: Smart Model Loader controls; Source / integrity through Download Manager selection, queueing and verified filename/hash return; and LoRA Stack wiring, strengths and AIR-only rows. Provide guides and screenshots for the current node set, including per-file integrity, explicit preset saving, encoder/LoRA limits, guidance wiring, VAE pairing and PuLID dependency setup.
  - Offer attention backend selection, Nunchaku CPU offload controls, memory cleanup and DynamicVRAM-aware block swap controls.
  - Provide image latent sizing with grouped aspect and resolution menus, editable divisibility, custom megapixel or fixed-pixel sizes, and batch size. Support native image latent handling for Qwen and Krea models.
  - Add CLIP Loader with dynamic ordered encoder rows, encoder-type selection, standard and GGUF loading, and a comma-separated clip_names output.
  - Add LoRA Stack and Apply with up to 60 rows, Model, CLIP split and Audio (LTX) modes, independent strengths, and native Nunchaku support with separate LoRA state for each model branch. Retain disabled or empty rows in the editor while applying only active file selections.
  - Add KSampler Pipe with compact sampler and seed controls, optional image or latent inputs, and independent Use pipe settings, Tiled decode, Alpha and Preview options. Sample complete batches with noise-mask support and return the updated PIPE, latent and decoded image.
  - Provide an Alpha option that defaults off, returning RGB after normal or tiled decoding. Enable it to preserve decoded transparency in the image output, PIPE and final preview. Input-image encoding follows the selected VAE's RGB/RGBA handling.
  - Display one sampler preview below the controls, transitioning from live sampling to the final decoded image. Scale the preview with the node and retain the chosen node size when controls wrap or workflows reload.
  - Provide searchable sampler menus in Smart Model Loader and KSampler Pipe, with immediate filtering, keyboard selection and the shared Jade styling in classic canvas and Nodes 2.0.
  - Provide exact 64-bit seed handling with compact −/+ buttons for manual changes, Randomize, Use last queued and Create fixed controls, plus increment and decrement shortcuts. Record concrete seeds in queued workflows and advance local seed controls after accepted submissions.
  - Provide searchable Smart Loader and LoRA presets with remembered save names, explicit overwrite and confirmed deletion. Smart Loader presets save the selected model setup and LoRAs while retaining each node's own Latent, Advanced settings and seeds when applied. Latent sizing and batch size remain runtime options saved in workflows.
  - Use the standard templates folder for new nodes and support copied v1 Smart Loader templates without installing v1 nodes. Read their settings into the new form with a save reminder, preserving the original file until the user explicitly saves and overwrites it or saves a converted copy.
  - Ship 22 selected Smart Loader presets in the structured format with model, encoder, VAE and source/integrity settings. Extract presets once during initial setup and record completion, preserving user edits and deletions across restarts and updates.
  - Provide per-file source and integrity fields with automatic AIR or HF repository/revision and SHA-256 autofill when selecting local models, encoders, VAEs and LoRAs. Read existing sidecars and matching verified download history without hashing or provider requests, preserve manual edits, and save provider metadata alongside verified downloads for later reuse. Support local SHA-256 recording and verification against expected hashes. Keep selected filenames visible when model files are missing.
  - Add a small filename rename button to model, encoder, VAE and LoRA selectors. Place LoRA rename immediately before the info icon in Smart Model Loader and LoRA Stack rows. Rename the local file together with its source/hash sidecars, preserve metadata, and update only the initiating field and file list. Keep folders, extensions and other loaders unchanged, with explicit preset saving.
  - Add Download Manager for CivitAI and Hugging Face with shared Jade styling and a matching dialog glow, comfortably sized controls, separate Source and View bars on one row, collapsible source details, provider file listings, per-file destination settings and page selection, verified downloads, a persistent queue, resumable retries and download bundles. Open it from a resource with its AIR or repository and revision already selected, then choose files and start downloads explicitly.
  - Offer shared download categories for standard and GGUF files, defaulting to model-storage folders with explicit diffusion_models, unet, text_encoders and clip choices. Keep output folders separate from downloads, identify matching storage-folder names by their parent paths, and retain selected model destinations across saved jobs, retries and bundles.
  - Fill the originating Model, CLIP, VAE or LoRA field with the final filename, source and SHA-256 after a verified download, independently of presets. Keep separate loaders and reordered rows associated with their selected jobs, preserve newer manual selections, support an explicit return choice when downloading multiple variants, and refresh local file lists and open pickers on completion.
  - Include VAE loading, text conditioning, PIPE input/output utilities, Qwen Image 2.1 scheduling, MiniMax Music 3 text encoding and optional Nunchaku PuLID integration.
  - Provide bundled GGUF integration with the gguf Python package (>=0.13.0,<0.20), plus explicit packaging, Transformers, SentencePiece and Protobuf dependencies. Keep both dependency manifests aligned and provide separate setup guidance for optional Nunchaku and PuLID dependencies.
  - Give every included node a unique [SML2] ID and a dedicated Smart Model Loader v2 menu, allowing both loader packs to register their complete node sets together. Keep frontend hooks and bundled workflows scoped to those IDs, with independent SML2 settings, API, notification and Download Manager namespaces.
