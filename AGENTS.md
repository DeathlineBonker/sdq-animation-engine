# AGENTS.md — Layer 0: Peta Workspace

Workspace produksi animasi lima stage Clief Notes, struktur ICM
exact. Baca file ini setiap membuka workspace; routing tugas di
`CONTEXT.md`, kontrak tiap stage di `CONTEXT.md` folder stage.

## Peta folder

```
AGENTS.md  CONTEXT.md  README.md     Layer 0-1: peta + routing
_shared/                             Layer 3 pabrik: brand, karakter,
                                     platform, aturan scene canonical
setup/questionnaire.md               konfigurasi pabrik sekali
_templates/video/                    cetakan video baru
_tools/  anim.py                     mesin stage, satu pintu perintah
gateway/                             Worker studio.ilhamsafari.com
videos/<slug>/                       produk per video
  brief.md  STATUS.md
  01-voice/ 02-words/ 03-cues/ 04-scene/ 05-render/
    CONTEXT.md    kontrak stage: Inputs/Process/Outputs/Checkpoint/Audit
    references/   aturan stage (Layer 3)
    input/        bahan stage ini
    output/       hasil stage ini, input stage berikutnya
```

## Routing

| Tugas | Pergi ke |
|---|---|
| Tugas apa pun | `CONTEXT.md` root |
| Kerja satu stage | `videos/<slug>/<stage>/CONTEXT.md` |
| Aturan bersama | `_shared/` |
| Video baru | `python3 anim.py new <slug>` |
| Ready check | `python3 anim.py check` |

## Aturan yang tidak berubah

- Manusia memastikan aturan/workflow benar dan mereview output
  tiap stage; AI menulis draft dan scene; mesin menjalankan job,
  validasi, pindah file, dan sync. Manusia tidak mengetik jalur.
- Stage berikutnya tidak jalan sebelum stage sebelumnya
  diapprove Henry di `STATUS.md`; mesin membaca status itu.
- Satu file satu pemilik: instruksi di CONTEXT.md, aturan di
  references/_shared, bahan di input/, hasil di output/.
  `script.md` manusia dan `performance.md` TTS file terpisah.
- Repo GitHub ini tempat kerja; yang tidak ter-commit belum ada.
  Biner besar lewat Git LFS; rahasia hanya env/Actions Secrets.
- HyperFrames pilihan alat kita Stage 4-5, bukan ajaran Skool.
  GSAP dan font lokal, tidak ada CDN saat render.
- Render resmi GitHub Actions; jangan install atau buat akun
  tanpa izin Henry. Perbaikan di stage pemilik masalah.
