"""Ready check + walk test mekanis workspace."""
import re
import shutil
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAGES = ["01-voice", "02-words", "03-cues", "04-scene", "05-render"]
RULES = {"01-voice": "voice-rules.md", "02-words": "words-rules.md",
         "03-cues": "cues-rules.md", "04-scene": "scene-rules.md",
         "05-render": "render-rules.md"}
FOUNDATION = [
    "AGENTS.md", "CLAUDE.md", "CONTEXT.md", "README.md", ".gitignore",
    ".gitattributes", ".env.example", "package.json", "package-lock.json",
    "requirements.txt", "anim.py",
    "_shared/brand.md", "_shared/platform-specs.md", "_shared/scene-rules.md",
    "_templates/video/brief.md", "_templates/video/STATUS.md",
    *[f"_templates/video/{s}/CONTEXT.md" for s in STAGES],
    *[f"_templates/video/{s}/references/{RULES[s]}" for s in STAGES],
    "_templates/video/01-voice/input/script.md",
    "_templates/video/01-voice/input/performance.md",
    "_templates/video/03-cues/output/cues.md",
    "_templates/video/04-scene/output/index.html",
    "_templates/video/04-scene/output/hyperframes.json",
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
    # Struktur ICM: tiap stage CONTEXT + references + input + output,
    # di template dan semua video; folder underscore lama dilarang.
    videos = [tpl] + [d for d in sorted((root / "videos").iterdir())
                      if d.is_dir()] if (root / "videos").is_dir() else [tpl]
    for vid in videos:
        for d in vid.iterdir():
            if d.is_dir() and re.match(r"0[1-5]_", d.name):
                problems.append(f"folder stage lama tersisa: {d.relative_to(root)}")
        for st in STAGES:
            base = vid / st
            for sub in ["CONTEXT.md", "references", "input", "output"]:
                if not (base / sub).exists():
                    problems.append(
                        f"struktur ICM kurang: {(base / sub).relative_to(root)}")
            ctx = base / "CONTEXT.md"
            if ctx.is_file():
                text = ctx.read_text()
                for sec in ["## Inputs", "## Process", "## Outputs",
                            "## Checkpoint", "## Audit"]:
                    if sec not in text:
                        problems.append(f"kontrak stage kurang {sec}: "
                                        f"{ctx.relative_to(root)}")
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
            if not (dest / s / "CONTEXT.md").is_file():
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
