"""Ready check + walk test mekanis workspace."""
import re
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGES = ["01_voice", "02_transcript", "03_cues", "04_scene", "05_render"]
FOUNDATION = [
    "AGENTS.md", "CLAUDE.md", "CONTEXT.md", "README.md", ".gitignore",
    ".gitattributes", ".env.example", "package.json", "package-lock.json",
    "requirements.txt", "anim.py",
    "_shared/brand.md", "_shared/platform-specs.md", "_shared/scene-rules.md",
    "_templates/video/brief.md",
    *[f"_templates/video/{s}/README.md" for s in STAGES],
    "_templates/video/01_voice/script.md", "_templates/video/03_cues/cues.md",
    "_templates/video/04_scene/index.html",
    "_templates/video/04_scene/hyperframes.json",
    "_tools/transcribe.py", "_tools/voice_elevenlabs.py", "_tools/render.py",
    "_tools/check_workspace.py",
    "tests/test_workspace.py", "tests/fixtures/words.json",
    "tests/fixtures/cues.md", "videos/.gitkeep", "setup/questionnaire.md",
    "LICENSE", "docs/source-map.md", ".github/workflows/animation.yml",
    "docs/github-actions.md",
]


def check(root: Path = ROOT) -> list:
    problems = []
    for rel in FOUNDATION:
        if not (root / rel).is_file():
            problems.append(f"file fondasi hilang: {rel}")
    tpl = root / "_templates" / "video"
    if [d.name for d in sorted(tpl.iterdir()) if d.is_dir()] != STAGES:
        problems.append("folder stage template tidak berurutan lima")
    for md in root.rglob("*.md"):
        if "node_modules" in md.parts or "videos" in md.parts:
            continue
        for target in re.findall(r"\]\(([^)#]+)\)", md.read_text(errors="ignore")):
            if "://" not in target and not (md.parent / target).exists():
                problems.append(f"link rusak di {md.relative_to(root)}: {target}")
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp) / "video-uji"
        shutil.copytree(tpl, dest)
        for s in STAGES:
            if not (dest / s / "README.md").is_file():
                problems.append(f"template tidak bisa disalin lengkap: {s}")
    return problems


def main() -> int:
    problems = check()
    if problems:
        print("CHECK GAGAL:")
        [print(" -", p) for p in problems]
        return 1
    print(f"CHECK LULUS: {len(FOUNDATION)} file fondasi, lima stage berurutan, "
          "link valid, template bisa disalin.")
    print("Mulai video baru: python3 anim.py new <nama-video>")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
