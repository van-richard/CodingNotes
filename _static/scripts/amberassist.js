// The build already contains highlighted code. Only replace it if main changed.
async function refreshTemplate(block) {
    const link = block.querySelector("p a");
    const label = block.querySelector("p span");
    const saved = block.querySelector("pre");
    try {
        const response = await fetch(link.href, {
            credentials: "omit",
            referrerPolicy: "no-referrer",
            signal: AbortSignal.timeout(8000),
        });
        if (!response.ok) return;
        const script = await response.text();
        if (!script.trim()) return;

        // Strip Pygments' line numbers from a copy for comparison.
        const original = saved?.cloneNode(true);
        original?.querySelectorAll(".linenos").forEach(number => number.remove());
        if (original?.textContent.trimEnd() !== script.trimEnd()) {
            const code = saved || document.createElement("pre");
            code.textContent = script;
            if (!saved) block.append(code);
        }
        if (label) label.textContent = " (main)";
    } catch {
        // Offline or timed out. Keep the saved copy and the source link.
    }
}

document.querySelectorAll(".amberassist").forEach(refreshTemplate);
