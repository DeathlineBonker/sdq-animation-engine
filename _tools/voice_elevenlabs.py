"""Stage Voice opsional: script -> voice.mp3 via ElevenLabs.

Hanya jalan atas permintaan Henry. Kunci dari ELEVENLABS_API_KEY dan
ELEVENLABS_VOICE_ID (env lokal / Actions Secrets), tidak pernah dari repo.
"""
import json
import os
import re
import urllib.request
from pathlib import Path


def run(video: Path) -> int:
    key = os.environ.get("ELEVENLABS_API_KEY")
    voice_id = os.environ.get("ELEVENLABS_VOICE_ID")
    if not key or not voice_id:
        print("ELEVENLABS_API_KEY / ELEVENLABS_VOICE_ID belum diisi"); return 1
    script = (video / "01_voice" / "script.md").read_text()
    m = re.search(r"## Teks final yang disetujui\s*(.+)", script, re.S)
    text = (m.group(1) if m else script).strip()
    text = re.sub(r"^_.*_$", "", text, flags=re.M).strip()
    if not text:
        print("teks final script kosong"); return 1
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}",
        data=json.dumps({"text": text,
                         "model_id": "eleven_multilingual_v2"}).encode(),
        headers={"xi-api-key": key, "Content-Type": "application/json",
                 "Accept": "audio/mpeg"})
    with urllib.request.urlopen(req) as resp:
        audio = resp.read()
    out = video / "01_voice" / "voice.mp3"
    out.write_bytes(audio)
    print(f"voice.mp3 ditulis ({len(audio)} byte). Dengar penuh sebelum Words.")
    return 0
