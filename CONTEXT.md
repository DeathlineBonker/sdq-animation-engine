# CONTEXT.md — Layer 1: Routing Tugas

| Tugas | Pergi ke | Muat |
|---|---|---|
| Aturan main workspace | `AGENTS.md` | seluruh file |
| Panduan manusia + perintah | `README.md` | seluruh file |
| Brief dan script video | `videos/<slug>/brief.md`, `01-voice/CONTEXT.md` | kontrak stage |
| Voice | `videos/<slug>/01-voice/CONTEXT.md` | Inputs di kontrak |
| Words | `videos/<slug>/02-words/CONTEXT.md` | Inputs di kontrak |
| Cues | `videos/<slug>/03-cues/CONTEXT.md` | Inputs di kontrak |
| Scene | `videos/<slug>/04-scene/CONTEXT.md` | Inputs di kontrak |
| Render | `videos/<slug>/05-render/CONTEXT.md` | Inputs di kontrak |
| Status review | `videos/<slug>/STATUS.md` | baris stage terkait |
| Identitas visual / gaya bahasa | `_shared/brand.md` | seluruh file |
| Karakter dan gaya bersama | `_shared/characters.md` | seluruh file |
| Ukuran, fps, format platform | `_shared/platform-specs.md` | seluruh file |
| Aturan scene HyperFrames | `_shared/scene-rules.md` | seluruh file |
| Cetakan video baru | `_templates/video/` | struktur stage |
| Alat mesin stage | `_tools/`, `anim.py` | perintah terkait |
| Gateway Space | `gateway/README.md` | seluruh file |
| Sumber metodologi vs pilihan kita | `docs/source-map.md` | seluruh file |
| Job GitHub Actions | `docs/github-actions.md` | seluruh file |
| Blueprint dan log eksperimen | `BLUEPRINT.md` | bagian terkait |

## Trigger

- `setup`: jalankan questionnaire sekali, semua pertanyaan
  sekaligus, tulis jawaban ke `_shared/brand.md` dan
  `_shared/characters.md`; placeholder atau penanda
  PROPOSED-PENDING memblokir job scene dan render di mesin.
- `status`: baca `videos/<slug>/STATUS.md`, laporkan gate tiap
  stage apa adanya, termasuk superseded dan yang menunggu
  review manusia; jangan klaim stage lewat tanpa bukti file.
