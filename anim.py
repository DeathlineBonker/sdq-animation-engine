#!/usr/bin/env python3
"""Satu pintu perintah workspace animasi.

  python3 anim.py new <nama-video>     folder video baru dari template
  python3 anim.py check                ready check workspace
  python3 anim.py words <folder-video> transcript bertiming (faster-whisper)
  python3 anim.py build <folder-video> timing scene dari words.json + cues
  python3 anim.py status <folder-video> status review per stage
  python3 anim.py voice <folder-video> voice Cloudflare Aura (VOICE_PROVIDER=elevenlabs untuk ElevenLabs)
  python3 anim.py stills <folder-video> still frame cek scene
  python3 anim.py render <folder-video> MP4 + salinan kecil (HyperFrames)
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "_tools"))


def cmd_new(name: str) -> int:
    if not name or "/" in name or name.startswith("."):
        print("nama video tidak valid"); return 2
    dest = ROOT / "videos" / name
    if dest.exists():
        print(f"videos/{name} sudah ada, tidak ditimpa"); return 1
    shutil.copytree(ROOT / "_templates" / "video", dest)
    print(f"videos/{name} dibuat dari template. Isi brief.md lalu review.")
    return 0


GATE = {"voice": "Brief/Script", "words": "1 Voice",
        "build": "3 Cues", "stills": "3 Cues", "render": "4 Scene"}


BRAND_GATED = {"build", "stills", "render"}
BRAND_BLOCKERS = ("placeholder", "belum ditentukan", "PROPOSED-PENDING")


def brand_gate_ok(root: Path = ROOT) -> bool:
    """Scene/render mustahil jalan selama brand placeholder atau
    art style masih PROPOSED-PENDING menunggu pilihan Henry."""
    for name in ("brand.md", "characters.md"):
        f = root / "_shared" / name
        if not f.is_file():
            print(f"gate brand: _shared/{name} belum ada")
            return False
        text = f.read_text()
        for marker in BRAND_BLOCKERS:
            if marker.lower() in text.lower():
                print(f"gate brand: _shared/{name} masih mengandung "
                      f"'{marker}'; setup/art style belum final, "
                      "scene dan render ditolak")
                return False
    return True


def gate_ok(video: Path, cmd: str) -> bool:
    """Mesin membaca STATUS.md: stage sebelumnya harus diapprove."""
    row = GATE.get(cmd)
    if not row:
        return True
    f = video / "STATUS.md"
    if not f.is_file():
        print(f"STATUS.md belum ada; gate {row} tidak bisa dicek")
        return False
    for line in f.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and cells[0] == row:
            if cells[1] == "diapprove":
                return True
            print(f"gate belum lewat: {row} berstatus {cells[1]} di STATUS.md")
            return False
    print(f"baris {row} tidak ada di STATUS.md")
    return False


def main(argv):
    if len(argv) < 2:
        print(__doc__); return 2
    cmd = argv[1]
    if cmd == "new" and len(argv) == 3:
        return cmd_new(argv[2])
    if cmd == "check":
        import check_workspace; return check_workspace.main()
    if cmd in ("words", "voice", "build", "status", "stills", "render") and len(argv) == 3:
        video = (ROOT / argv[2]).resolve() if not Path(argv[2]).is_absolute() else Path(argv[2])
        if not video.is_dir():
            print(f"folder video tidak ada: {video}"); return 1
        if cmd != "status" and not gate_ok(video, cmd):
            return 1
        if cmd in BRAND_GATED and not brand_gate_ok():
            return 1
        if cmd == "build":
            import build_scene; return build_scene.run(video)
        if cmd == "status":
            f = video / "STATUS.md"
            print(f.read_text() if f.is_file() else "STATUS.md belum ada")
            return 0 if f.is_file() else 1
        if cmd == "words":
            import transcribe; return transcribe.run(video)
        if cmd == "voice":
            import os
            if os.environ.get("VOICE_PROVIDER") == "elevenlabs":
                import voice_elevenlabs; return voice_elevenlabs.run(video)
            import voice_cloudflare; return voice_cloudflare.run(video)
        import render
        return render.stills(video) if cmd == "stills" else render.render(video)
    print(__doc__); return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
