"""Bangun data timing scene dari words.json + cues.md (mekanis, akurat).

Caption dan beat di scene TIDAK dibakar manual: alat ini membaca
02-words/output/words.json (timing per kata dari voice) dan
03-cues/output/cues.md (storyboard per beat), lalu menulis blok JSON di
antara penanda TIMING-DATA di 04-scene/output/index.html.
"""
import json
import re
from pathlib import Path

BEGIN = "/*TIMING-DATA-BEGIN*/"
END = "/*TIMING-DATA-END*/"


def parse_cues(text: str) -> list:
    beats = []
    for line in text.splitlines():
        m = re.match(r"\|\s*([\d.]+)\s*[–-]\s*([\d.]+)\s*\|(.+)", line)
        if not m:
            continue
        cells = [c.strip() for c in m.group(3).strip().strip("|").split("|")]
        beats.append({"start": float(m.group(1)), "end": float(m.group(2)),
                      "trigger": cells[0] if cells else "",
                      "scene": cells[1] if len(cells) > 1 else "",
                      "action": cells[2] if len(cells) > 2 else "",
                      "camera": cells[3] if len(cells) > 3 else "",
                      "transition": cells[4] if len(cells) > 4 else "",
                      "onscreen": cells[5] if len(cells) > 5 else ""})
    return beats


def build(video: Path) -> dict:
    words = json.loads((video / "02-words" / "output" / "words.json").read_text())
    beats = parse_cues((video / "03-cues" / "output" / "cues.md").read_text())
    if not words:
        raise SystemExit("words.json kosong")
    if not beats:
        raise SystemExit("cues.md tidak punya beat terbaca (format | 0.0–2.0 | ...)")
    duration = max(w["end"] for w in words)
    return {"duration": round(duration + 0.4, 2), "words": words, "beats": beats}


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
          f"durasi {data['duration']}s")
    return 0
