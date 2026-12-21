# AGENTS.md — Peta Workspace Animasi

Workspace ini memproduksi animasi lima stage mengikuti metodologi Skool
Clief Notes. Baca file ini setiap kali membuka workspace.

## Lima stage (berurutan, berhenti untuk review Henry di tiap stage)

1. **Voice** `01_voice/` — script disetujui menjadi `voice.mp3` yang disetujui.
2. **Words** `02_transcript/` — audio menjadi `transcript.md` + `words.json` tercek.
3. **Cues** `03_cues/` — transcript menjadi `cues.md` yang disetujui.
4. **Scene** `04_scene/` — cues menjadi komposisi HyperFrames `index.html`;
   timing dibangun mekanis dari words.json + cues (`anim.py build`),
   still frame per beat dicek sebelum render final.
5. **Render** `05_render/` — scene + audio menjadi MP4 + salinan kecil, ditonton penuh.

Brief dan script direview **sebelum** Stage 1. Perbaikan dilakukan di stage
pemilik masalah, bukan ditambal di stage berikutnya.

## Aturan

- Satu folder baru per video di `videos/<nama-video>/`; jangan menimpa video lain.
- Tempat kerja adalah repo GitHub ini. Setiap perubahan di-commit ke sini
  dan dicek dari sini: script, voice, timing caption, storyboard per beat,
  scene, stills, render. Salinan lokal agent hanya staging sementara,
  bukan sumber kebenaran; yang tidak ter-commit dianggap belum ada.
- Semua asset persist di repo ini (biner besar lewat Git LFS). Rahasia tidak
  pernah masuk repo: kunci hanya di `.env` lokal atau GitHub Actions Secrets.
- Jangan install apa pun atau membuat akun tanpa izin Henry dulu.
- HyperFrames adalah pilihan alat kita untuk Stage 4–5, bukan ajaran Skool.
  GSAP dan font dibundel lokal; tidak ada CDN saat render.
- Render resmi di GitHub Actions (`.github/workflows/animation.yml`);
  lokal hanya untuk cek cepat lewat `anim.py`.
- Status review hidup di `videos/<nama-video>/STATUS.md`; stage berikutnya
  tidak dibuat sebelum stage sebelumnya diapprove Henry di file itu.
- Karakter/gaya bersama di `_shared/characters.md`, dipakai ulang semua video.
- Mulai video baru: `python3 anim.py new <nama-video>`.
- Ready check: `python3 anim.py check`.

## Separation of concern (Henry, 2026-12-21)

Satu file = satu pemilik = satu tujuan, di semua stage dan surface.
Naskah manusia (`script.md`) dan naskah yang dibaca AI/TTS
(`performance.md`) file terpisah. File konten berisi persis yang
diproses stage berikutnya: tanpa catatan, tanpa parsing bagian.
Instruksi hidup di README/template. Format file teks `.md`.
