"""Compile cues prosa ke timing scene (mekanis, akurat, cara Jake).

Storyboard 03-cues/output/cues.md adalah prosa per beat:
  ## Beat: <id> — "<frasa persis yang diucapkan>"
  instruksi visual ... Teks layar: KATA KUNCI

Mesin mencocokkan tiap frasa ke 02-words/output/words.json secara
berurutan, menulis 03-cues/output/compiled-cues.json
[{cue, start, end, said}], dan gagal keras sambil melaporkan
mismatch bila ada frasa tidak ketemu. Timing tidak ditebak.
Blok TIMING-DATA di 04-scene/output/index.html dibangun dari
compiled cues + words.
"""
import json
import re
from pathlib import Path

BEGIN = "/*TIMING-DATA-BEGIN*/"
END = "/*TIMING-DATA-END*/"
HEADING = re.compile(r'^##\s+Beat:\s*([\w-]+)\s*[—-]\s*"([^"]+)"\s*$', re.M)


def _norm(word: str) -> str:
    return re.sub(r"[^a-z0-9]", "", word.lower())


def parse_cues(text: str) -> list:
    """Beat prosa dari cues.md: id, frasa, instruksi, teks layar."""
    beats = []
    matches = list(HEADING.finditer(text))
    for i, m in enumerate(matches):
        body = text[m.end():matches[i + 1].start() if i + 1 < len(matches)
                    else len(text)].strip()
        onscreen = ""
        om = re.search(r"Teks layar:\s*(.+)", body)
        if om:
            onscreen = om.group(1).strip()
            body = (body[:om.start()] + body[om.end():]).strip()
        beats.append({"cue": m.group(1), "said": m.group(2).strip(),
                      "instruction": " ".join(body.split()),
                      "onscreen": onscreen})
    return beats


def compile_cues(beats: list, words: list) -> list:
    """Cocokkan frasa cue ke timing kata asli, berurutan.

    Gagal keras (SystemExit) dengan daftar mismatch bila ada frasa
    yang tidak ketemu persis di words.json sesudah posisi terakhir.
    """
    norm_words = [_norm(w["word"]) for w in words]
    compiled, mismatches, cursor = [], [], 0
    for beat in beats:
        phrase = [_norm(w) for w in beat["said"].split()]
        phrase = [w for w in phrase if w]
        found = -1
        for i in range(cursor, len(words) - len(phrase) + 1):
            if norm_words[i:i + len(phrase)] == phrase:
                found = i
                break
        if found < 0:
            mismatches.append(
                f"cue '{beat['cue']}': frasa tidak ketemu di words.json: "
                f"\"{beat['said']}\"")
            continue
        compiled.append({**beat,
                         "start": words[found]["start"],
                         "end": words[found + len(phrase) - 1]["end"]})
        cursor = found + len(phrase)
    if mismatches:
        raise SystemExit("MISMATCH cues vs words.json:\n- "
                         + "\n- ".join(mismatches))
    # Beat berakhir saat beat berikutnya mulai; beat terakhir di
    # akhir kata terakhirnya.
    for i, c in enumerate(compiled):
        if i + 1 < len(compiled):
            c["end"] = compiled[i + 1]["start"]
    return compiled


def build(video: Path) -> dict:
    words = json.loads((video / "02-words" / "output" / "words.json").read_text())
    beats = parse_cues((video / "03-cues" / "output" / "cues.md").read_text())
    if not words:
        raise SystemExit("words.json kosong")
    if not beats:
        raise SystemExit(
            'cues.md tidak punya beat prosa terbaca '
            '(format ## Beat: id — "frasa")')
    compiled = compile_cues(beats, words)
    out = video / "03-cues" / "output" / "compiled-cues.json"
    out.write_text(json.dumps(
        [{"cue": c["cue"], "start": c["start"], "end": c["end"],
          "said": c["said"]} for c in compiled],
        ensure_ascii=False, indent=2) + "\n")
    duration = max(w["end"] for w in words)
    return {"duration": round(duration + 0.4, 2), "words": words,
            "beats": compiled}


def run(video: Path) -> int:
    data = build(video)
    scene = video / "04-scene" / "output" / "index.html"
    html = scene.read_text()
    if BEGIN not in html or END not in html:
        print("penanda TIMING-DATA tidak ada di 04-scene/output/index.html"); return 1
    block = BEGIN + "\nconst TIMING = " + json.dumps(data) + ";\n" + END
    html = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), block, html, flags=re.S)
    html = re.sub(r'(id="root"[^>]*data-duration=")[\d.]+(")',
                  rf"\g<1>{data['duration']}\g<2>", html)
    html = html.replace('data-duration="99"', f'data-duration="{data["duration"]}"')
    scene.write_text(html)
    print(f"timing dibangun: {len(data['words'])} kata, {len(data['beats'])} beat, "
          f"durasi {data['duration']}s; compiled-cues.json ditulis, "
          f"mismatch: tidak ada")
    return 0
