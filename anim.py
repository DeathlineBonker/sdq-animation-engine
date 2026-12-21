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
