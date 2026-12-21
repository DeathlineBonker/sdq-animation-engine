"""Stage Voice: script -> voice.mp3 via Cloudflare Workers AI Aura-2.

Pilihan Henry 2026-12-21 untuk konten Inggris. Secret dari
CLOUDFLARE_ACCOUNT_ID / CLOUDFLARE_API_TOKEN (env / Actions Secrets),
tidak pernah dari repo. Speaker default luna, ganti via AURA_SPEAKER.
"""
import json
import os
import re
import urllib.request
from pathlib import Path


def read_performance_text(video: Path) -> str:
    """performance.md dibaca utuh persis; script.md tidak pernah dibaca TTS."""
    f = video / "01-voice" / "input" / "performance.md"
    if not f.exists():
        raise FileNotFoundError("01-voice/input/performance.md belum ada")
    return f.read_text().strip()


def run(video: Path) -> int:
    account = os.environ.get("CLOUDFLARE_ACCOUNT_ID")
    token = os.environ.get("CLOUDFLARE_API_TOKEN")
    if not account or not token:
        print("CLOUDFLARE_ACCOUNT_ID / CLOUDFLARE_API_TOKEN belum diisi"); return 1
    try:
        text = read_performance_text(video)
    except FileNotFoundError as e:
        print(e); return 1
    if not text:
        print("performance.md kosong"); return 1
    print("INPUT TTS PERSIS:\n" + text)
    req = urllib.request.Request(
        f"https://api.cloudflare.com/client/v4/accounts/{account}"
        "/ai/run/@cf/deepgram/aura-2-en",
        data=json.dumps({"text": text,
                         "speaker": os.environ.get("AURA_SPEAKER", "luna"),
                         "encoding": "mp3"}).encode(),
        headers={"Authorization": f"Bearer {token}",
                 "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        audio = resp.read()
    if len(audio) < 1000:
        print(f"respons Aura mencurigakan kecil ({len(audio)} byte): {audio[:200]!r}")
        return 1
    out = video / "01-voice" / "output" / "voice.mp3"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(audio)
    print(f"voice.mp3 ditulis ({len(audio)} byte, {len(text)} karakter). "
          "Dengar penuh sebelum Words.")
    return 0
