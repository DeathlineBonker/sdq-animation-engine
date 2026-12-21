import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "_tools"))


class TestWorkspace(unittest.TestCase):
    def test_foundation_check(self):
        import check_workspace
        self.assertEqual(check_workspace.check(), [])
        self.assertEqual(len(check_workspace.FOUNDATION), 44)

    def test_new_creates_complete_video_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            # salin fondasi minimal yang dibutuhkan anim.py new
            import shutil
            ws = Path(tmp)
            shutil.copytree(ROOT / "_templates", ws / "_templates")
            (ws / "videos").mkdir()
            shutil.copyfile(ROOT / "anim.py", ws / "anim.py")
            r1 = subprocess.run([sys.executable, "anim.py", "new", "uji"],
                                cwd=ws, capture_output=True, text=True)
            self.assertEqual(r1.returncode, 0, r1.stdout + r1.stderr)
            for stage in ["01-voice", "02-words", "03-cues",
                          "04-scene", "05-render"]:
                base = ws / "videos/uji" / stage
                self.assertTrue((base / "CONTEXT.md").is_file())
                self.assertTrue((base / "references").is_dir())
                self.assertTrue((base / "input").is_dir())
                self.assertTrue((base / "output").is_dir())
            r2 = subprocess.run([sys.executable, "anim.py", "new", "uji"],
                                cwd=ws, capture_output=True, text=True)
            self.assertNotEqual(r2.returncode, 0)

    def test_fixture_words_timing(self):
        words = json.loads((ROOT / "tests/fixtures/words.json").read_text())
        self.assertTrue(words)
        for w in words:
            self.assertLess(w["start"], w["end"])
        starts = [w["start"] for w in words]
        self.assertEqual(starts, sorted(starts))

    def test_build_scene_timing_from_words_and_cues(self):
        import build_scene, shutil
        with tempfile.TemporaryDirectory() as tmp:
            video = Path(tmp) / "uji"
            shutil.copytree(ROOT / "_templates/video", video)
            (video / "02-words/output/words.json").write_text(
                (ROOT / "tests/fixtures/words.json").read_text())
            (video / "03-cues/output/cues.md").write_text(
                "# Cues\n\n"
                '## Beat: satu — "Satu ide kecil"\n\n'
                "Tokoh muncul besar. Teks layar: SATU IDE\n\n"
                '## Beat: menang — "yang jelas menang"\n\n'
                "Tokoh berlari. Teks layar: MENANG\n")
            self.assertEqual(build_scene.run(video), 0)
            html = (video / "04-scene/output/index.html").read_text()
            self.assertIn('"word": "menang"', html)
            self.assertIn('"onscreen": "MENANG"', html)
            compiled = json.loads(
                (video / "03-cues/output/compiled-cues.json").read_text())
            self.assertEqual([c["cue"] for c in compiled],
                             ["satu", "menang"])
            self.assertEqual(compiled[0]["start"], 0.5)
            self.assertEqual(compiled[0]["end"], 2.5)
            self.assertEqual(compiled[1]["end"], 5.1)
            self.assertTrue((video / "STATUS.md").is_file())
            import render
            self.assertEqual(render.beat_times(video),
                             [0.55, 1.5, 2.45, 2.55, 3.8, 5.05])

    def test_cues_mismatch_fails_loudly(self):
        import build_scene
        words = json.loads((ROOT / "tests/fixtures/words.json").read_text())
        beats = build_scene.parse_cues(
            '## Beat: x — "frasa yang tidak ada"\n\nTokoh diam.\n')
        with self.assertRaises(SystemExit) as cm:
            build_scene.compile_cues(beats, words)
        self.assertIn("MISMATCH", str(cm.exception))
        self.assertIn("frasa yang tidak ada", str(cm.exception))

    def test_performance_file_read_exactly(self):
        # Separation: TTS membaca performance.md utuh, script.md tidak pernah.
        sys.path.insert(0, str(ROOT / "_tools"))
        import voice_cloudflare
        video = ROOT / "videos/stop-collecting-courses"
        text = voice_cloudflare.read_performance_text(video)
        self.assertEqual(text, (video / "01-voice/input/performance.md")
                         .read_text().strip())
        self.assertTrue(text.startswith("Stop collecting courses. . ."))
        self.assertNotIn("#", text)

    def test_icm_structure_all_videos(self):
        stages = ["01-voice", "02-words", "03-cues", "04-scene", "05-render"]
        roots = [ROOT / "_templates/video",
                 ROOT / "videos/stop-collecting-courses",
                 ROOT / "videos/contoh-pertama"]
        for vid in roots:
            for d in vid.iterdir():
                self.assertIsNone(
                    __import__("re").match(r"0[1-5]_", d.name),
                    f"folder stage lama tersisa: {d}")
            for st in stages:
                base = vid / st
                ctx = (base / "CONTEXT.md").read_text()
                self.assertTrue(25 <= len(ctx.splitlines()) <= 80, base)
                for sec in ["## Inputs", "## Process", "## Outputs",
                            "## Checkpoint", "## Audit"]:
                    self.assertIn(sec, ctx)
                self.assertTrue(list((base / "references").glob("*.md")))
                self.assertTrue((base / "input").is_dir())
                self.assertTrue((base / "output").is_dir())

    def test_brand_gate_refuses_pending_and_passes_when_final(self):
        # Gate brand: placeholder/PROPOSED-PENDING menolak scene dan
        # render; sesudah penanda dihapus di salinan temp, lulus.
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "anim_gate", ROOT / "anim.py")
        anim = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(anim)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "_shared").mkdir()
            (root / "_shared/brand.md").write_text(
                "PROPOSED-PENDING art style")
            (root / "_shared/characters.md").write_text("final")
            self.assertFalse(anim.brand_gate_ok(root))
            (root / "_shared/brand.md").write_text(
                "Brand placeholder jujur, belum ditentukan")
            self.assertFalse(anim.brand_gate_ok(root))
            (root / "_shared/brand.md").write_text("Brand final Henry")
            self.assertTrue(anim.brand_gate_ok(root))
        # Keadaan repo sekarang: art style final Henry 2026-12-21,
        # gate brand lulus (gate STATUS stage tetap terpisah).
        self.assertTrue(anim.brand_gate_ok(ROOT))

    def test_example_render_if_present(self):
        mp4 = ROOT / "videos/contoh-pertama/05-render/output/contoh-pertama.mp4"
        if not mp4.is_file():
            self.skipTest("render contoh belum dibuat")
        probe = subprocess.run(
            ["ffprobe", "-v", "quiet", "-print_format", "json",
             "-show_streams", "-show_format", str(mp4)],
            capture_output=True, text=True)
        info = json.loads(probe.stdout)
        kinds = [s["codec_type"] for s in info["streams"]]
        self.assertIn("video", kinds)
        self.assertIn("audio", kinds)
        self.assertGreater(float(info["format"]["duration"]), 5)


if __name__ == "__main__":
    unittest.main()
