"""Stage Words: voice.mp3 -> transcript.md + words.json (faster-whisper).

Mesin mengambil timing per kata dari audio, lalu kata diselaraskan
otomatis ke script yang diapprove (01-voice/input/script.md).
Transcript selalu persis script; tidak ada koreksi manual.
Model diunduh sekali saat pertama jalan (di Actions: cache).
"""
import difflib
import json
import os
import re
from pathlib import Path


def script_words(video: Path) -> list:
    f = video / "01-voice" / "input" / "script.md"
    if not f.is_file():
        return []
    text = re.sub(r"^#.*$", "", f.read_text(), flags=re.M)
    return [w.strip(".,:;!?\"'()") for w in text.split()
            if w.strip(".,:;!?\"'()")]


def align(heard: list, script: list) -> list:
    """Timing dari yang didengar, kata dari script yang diapprove."""
    if not script:
        return heard
    norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
    sm = difflib.SequenceMatcher(
        None, [norm(w["word"]) for w in heard],
        [norm(w) for w in script], autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                out.append({**heard[i1 + k], "word": script[j1 + k]})
        elif tag in ("replace", "insert"):
            if i2 > i1:
                start, end = heard[i1]["start"], heard[i2 - 1]["end"]
            elif out:
                start = end = out[-1]["end"]
            elif heard:
                start = end = heard[0]["start"]
            else:
                start = end = 0.0
            n = j2 - j1
            for k in range(n):
                out.append({
                    "word": script[j1 + k],
                    "start": round(start + (end - start) * k / n, 3),
                    "end": round(start + (end - start) * (k + 1) / n, 3)})
    return out


def run(video: Path) -> int:
    audio = video / "01-voice" / "output" / "voice.mp3"
    if not audio.is_file():
        print(f"tidak ada {audio}"); return 1
    from faster_whisper import WhisperModel
    model_name = os.environ.get("WHISPER_MODEL", "small")
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, _info = model.transcribe(
        str(audio),
        language=os.environ.get("WHISPER_LANGUAGE", "en"),
        word_timestamps=True)
    heard, lines = [], []
    for seg in segments:
        lines.append((seg.start, seg.end))
        for w in seg.words or []:
            heard.append({"word": w.word.strip(),
                          "start": round(w.start, 3),
                          "end": round(w.end, 3)})
    words = align(heard, script_words(video))
    out = video / "02-words" / "output"
    out.mkdir(parents=True, exist_ok=True)
    (out / "words.json").write_text(
        json.dumps(words, ensure_ascii=False, indent=2))
    body = []
    for start, end in lines:
        seg_words = [w["word"] for w in words
                     if start - 0.01 <= w["start"] < end - 0.01 or (start == lines[-1][0] and w["start"] >= start - 0.01)]
        if seg_words:
            body.append(f"[{start:07.2f}–{end:07.2f}] "
                        + " ".join(seg_words))
    (out / "transcript.md").write_text(
        "# Transcript\n\n" + "\n".join(body) +
        "\n\nKata diselaraskan mesin ke script yang diapprove; "
        "timing dari audio. Cek sambil mendengar sebelum cues.\n")
    print(f"{len(words)} kata -> {out}/transcript.md + words.json")
    return 0
