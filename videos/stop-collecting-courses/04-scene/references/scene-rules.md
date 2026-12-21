# Aturan Stage Scene

Aturan HyperFrames canonical ada di `_shared/scene-rules.md`
di root workspace; file ini hanya aturan stage ini, tidak
menduplikasi aturan canonical.

- Timing caption dan beat dibangun mekanis dari words.json dan
  cues oleh `_tools/build_scene.py`; tidak dibakar manual.
- Still frame diambil di awal, tengah, akhir tiap beat untuk
  review manusia sebelum render final.
- Karakter dan elemen bersama dari `_shared/characters.md`;
  gaya tidak didefinisikan ulang per video.
- Asset staging render di `output/assets/` disiapkan mesin dari
  voice stage 1 dan GSAP lokal; bukan sumber kebenaran.
