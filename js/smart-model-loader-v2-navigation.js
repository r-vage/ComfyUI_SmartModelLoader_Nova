import { app } from './comfy/index.js';

/** Forward canvas navigation blocked by classic and Nodes 2.0 DOM widgets. */
export function forwardCanvasNavigation(root) {
    const pointer = event => {
        if (event.button !== 1 && !(event.buttons & 4)) return;
        const canvas = app.canvas?.canvas;
        if (!canvas || event.defaultPrevented) return;
        event.preventDefault(); event.stopPropagation();
        // Let ComfyUI own the pan gesture and pointer capture, even when the
        // pointer leaves this panel. Primary clicks still belong to controls.
        canvas.dispatchEvent(new PointerEvent(event.type, event));
    };
    const wheel = event => {
        const canvas = app.canvas?.canvas;
        if (!canvas || event.defaultPrevented) return;
        event.preventDefault(); event.stopPropagation();
        // Passing the event itself lets Chromium replace a zero delta with
        // a stale wheelDeltaX/Y tick, including at the end of a pinch.
        const { deltaMode, deltaX, deltaY, deltaZ, clientX, clientY, ctrlKey, metaKey, shiftKey, altKey } = event;
        canvas.dispatchEvent(new WheelEvent('wheel', {
            deltaMode, deltaX, deltaY, deltaZ, clientX, clientY,
            ctrlKey, metaKey, shiftKey, altKey, bubbles: true, cancelable: true,
        }));
    };
    const events = ['pointerdown', 'pointermove', 'pointerup'];
    for (const name of events) root.addEventListener(name, pointer, true);
    // Bubble only: focused fields and scrollable menus can keep their wheel.
    // Vue's ancestor handler already stops events it forwards to the canvas.
    root.addEventListener('wheel', wheel, { passive: false });
    return () => {
        for (const name of events) root.removeEventListener(name, pointer, true);
        root.removeEventListener('wheel', wheel);
    };
}
