# Workspace Animasi Self Dev Quest

Workspace produksi animasi lima stage: Voice, Words, Cues, Scene, Render.
Semua asset persist di repo ini; computing berat (transcript, render) berjalan
di GitHub Actions dan hasilnya kembali sebagai artifact + commit ke repo.

## Mulai video baru

```bash
python3 anim.py new nama-video
```

Folder `videos/nama-video/` lahir dari `_templates/video/` dengan lima folder
stage. Isi `brief.md`, review, isi `01-voice/input/script.md` dan
`01-voice/input/performance.md`, review, lalu:

| Stage | Perintah / aksi | Review Henry |
|---|---|---|
| Voice | rekam manual, atau `python3 anim.py voice videos/nama-video` (ElevenLabs, hanya atas permintaan) | dengar penuh vs script |
| Words | workflow Actions job `words`, atau `python3 anim.py words videos/nama-video` | dengar sambil baca transcript |
| Cues | agent menulis `03-cues/output/cues.md` dari transcript tercek | setujui urutan + penekanan |
| Scene | agent menulis `04-scene/output/index.html`; `python3 anim.py stills videos/nama-video` | cek still frame |
| Render | workflow Actions job `render`, atau `python3 anim.py render videos/nama-video` | tonton MP4 penuh dengan suara |

Ready check kapan pun: `python3 anim.py check`.
Detail Actions: `docs/github-actions.md`. Sumber metodologi: `docs/source-map.md`.
