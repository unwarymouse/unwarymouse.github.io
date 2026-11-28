"""Regenerate peaks.js (waveform shapes) from preview/*.wav. Run: python peaks.py"""
import array
import json
import pathlib
import wave

BARS = 72
root = pathlib.Path(__file__).parent
peaks = {}

for path in sorted((root / "preview").glob("*.wav")):
    with wave.open(str(path), "rb") as w:
        assert w.getsampwidth() == 2, f"{path.name}: expected 16-bit PCM"
        samples = array.array("h", w.readframes(w.getnframes()))
    size = max(1, len(samples) // BARS)
    levels = [max(map(abs, samples[i * size:(i + 1) * size]), default=0) for i in range(BARS)]
    top = max(levels) or 1
    peaks[path.name] = [round(100 * v / top) for v in levels]

(root / "peaks.js").write_text(
    "window.PEAKS = " + json.dumps(peaks, separators=(",", ":")) + ";\n", encoding="utf-8"
)
print(f"{len(peaks)} waveforms written to peaks.js")
