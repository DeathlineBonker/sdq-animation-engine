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


def extract_performance_text(script: str) -> str:
    """Teks performa didahulukan; catatan miring _..._ tidak dibaca."""
    m = (re.search(r"## Teks performa[^\n]*\n(.+)", script, re.S)
         or re.search(r"## Teks final yang disetujui\s*(.+)", script, re.S))
    text = (m.group(1) if m else script).strip()
    return re.sub(r"^_.*?_\s*$", "", text, flags=re.M | re.S).strip()


def run(video: Path) -> int:
    account = os.environ.get("CLOUDFLARE_ACCOUNT_ID")
    token = os.environ.get("CLOUDFLARE_API_TOKEN")
    if not account or not token:
        print("CLOUDFLARE_ACCOUNT_ID / CLOUDFLARE_API_TOKEN belum diisi"); return 1
    script = (video / "01_voice" / "script.md").read_text()
    text = extract_performance_text(script)
    if not text:
        print("teks final script kosong"); return 1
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
    out = video / "01_voice" / "voice.mp3"
    out.write_bytes(audio)
    print(f"voice.mp3 ditulis ({len(audio)} byte, {len(text)} karakter). "
          "Dengar penuh sebelum Words.")
    return 0
