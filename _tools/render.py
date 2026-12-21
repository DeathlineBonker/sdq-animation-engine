"""Stage Scene/Render: pembungkus CLI HyperFrames.

Menyiapkan salinan staging assets/voice.mp3 + assets/gsap.min.js di folder
scene (asli persist di 01-voice/output dan node_modules), menjalankan check,
snapshot stills, render MP4 + salinan kecil, verifikasi FFprobe.
Telemetry HyperFrames dimatikan.
"""
import json
import os
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV = {**os.environ, "HYPERFRAMES_NO_TELEMETRY": "1", "DO_NOT_TRACK": "1"}
# Mesin dengan HOME group-writable ditolak HyperFrames untuk cache Chrome;
# HYPERFRAMES_HOME menunjuk HOME privat alternatif bila diperlukan.
if os.environ.get("HYPERFRAMES_HOME"):
    ENV["HOME"] = os.environ["HYPERFRAMES_HOME"]
    tmp = Path(os.environ["HYPERFRAMES_HOME"]) / "tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    ENV.setdefault("TMPDIR", str(tmp))


def _prepare(video: Path) -> Path:
    scene = video / "04-scene" / "output"
    assets = scene / "assets"
    assets.mkdir(parents=True, exist_ok=True)
    voice = video / "01-voice" / "output" / "voice.mp3"
    if voice.is_file():
        shutil.copyfile(voice, assets / "voice.mp3")
    gsap = ROOT / "node_modules" / "gsap" / "dist" / "gsap.min.js"
    if not gsap.is_file():
        raise SystemExit("gsap belum terinstall: jalankan npm ci dulu")
    shutil.copyfile(gsap, assets / "gsap.min.js")
    return scene


def _hf(*args) -> int:
    cmd = ["npx", "hyperframes", *args]
    print("+", " ".join(cmd))
    return subprocess.run(cmd, cwd=ROOT, env=ENV).returncode


def beat_times(video: Path) -> list:
    """Awal/tengah/akhir tiap beat cues, untuk review Stage 4."""
    import build_scene, json
    words = json.loads((video / "02-words" / "output" / "words.json").read_text())
    beats = build_scene.compile_cues(
        build_scene.parse_cues((video / "03-cues" / "output" / "cues.md").read_text()),
        words)
    times = []
    for b in beats:
        times += [round(b["start"] + 0.05, 2),
                  round((b["start"] + b["end"]) / 2, 2),
                  round(max(b["end"] - 0.05, b["start"]), 2)]
    return times


def stills(video: Path) -> int:
    scene = _prepare(video)
    out = video / "05-render" / "output" / "stills"
    out.mkdir(parents=True, exist_ok=True)
    rc = _hf("check", str(scene))
    if rc != 0:
        return rc
    times = beat_times(video) or [0.5, 2.5, 4.5]
    print("stills per beat:", ",".join(str(t) for t in times))
    return _hf("snapshot", str(scene), "--at",
               ",".join(str(t) for t in times), "--output", str(out))


def render(video: Path) -> int:
    scene = _prepare(video)
    out_dir = video / "05-render" / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    rc = _hf("check", str(scene))
    if rc != 0:
        return rc
    frames_dir = out_dir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    rc = _hf("snapshot", str(scene), "--frames", "1672",
             "--range", "0,27.86", "--output", str(frames_dir))
    if rc != 0:
        return rc
    main_mp4 = out_dir / f"{video.name}.mp4"
    rc = _hf("render", str(scene), "--output", str(main_mp4),
             "--fps", "60", "--quality", "delivery")
    if rc != 0:
        return rc
    phone = out_dir / f"{video.name}-phone.mp4"
    rc = subprocess.run(
        ["ffmpeg", "-y", "-i", str(main_mp4),
         "-vf", "scale='min(720,iw)':-2", "-c:v", "libx264", "-crf", "26",
         "-preset", "medium", "-c:a", "aac", "-b:a", "96k",
         "-movflags", "+faststart", str(phone)],
        env=ENV).returncode
    if rc != 0:
        return rc
    probe = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json",
         "-show_format", "-show_streams", str(main_mp4)],
        capture_output=True, text=True)
    info = json.loads(probe.stdout)
    kinds = [s["codec_type"] for s in info["streams"]]
    print(f"MP4 {main_mp4} durasi {info['format']['duration']}s "
          f"streams {kinds} ukuran {main_mp4.stat().st_size} byte")
    print(f"salinan kecil {phone} ukuran {phone.stat().st_size} byte")
    return 0 if "video" in kinds and "audio" in kinds else 1
