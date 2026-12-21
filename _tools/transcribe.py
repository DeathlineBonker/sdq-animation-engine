"""Stage Words: voice.mp3 -> transcript.md + words.json (faster-whisper).

Model diunduh sekali saat pertama jalan (di Actions: tersimpan di cache).
"""
import json
import os
from pathlib import Path


def run(video: Path) -> int:
    audio = video / "01-voice" / "output" / "voice.mp3"
    if not audio.is_file():
        print(f"tidak ada {audio}"); return 1
    from faster_whisper import WhisperModel
    model_name = os.environ.get("WHISPER_MODEL", "small")
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, _info = model.transcribe(
        str(audio), language=os.environ.get("WHISPER_LANGUAGE") or None,
        word_timestamps=True)
    words, lines = [], []
    for seg in segments:
        lines.append(f"[{seg.start:07.2f}–{seg.end:07.2f}] {seg.text.strip()}")
        for w in seg.words or []:
            words.append({"word": w.word.strip(),
                          "start": round(w.start, 3), "end": round(w.end, 3)})
    out = video / "02-words" / "output"
    out.mkdir(parents=True, exist_ok=True)
    (out / "words.json").write_text(json.dumps(words, ensure_ascii=False, indent=2))
    (out / "transcript.md").write_text(
        "# Transcript\n\n" + "\n".join(lines) +
        "\n\nCek sambil mendengar sebelum cues dibuat.\n")
    print(f"{len(words)} kata -> {out}/transcript.md + words.json")
    return 0
