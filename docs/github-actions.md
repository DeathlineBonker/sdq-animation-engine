# GitHub Actions — Words & Render

Workflow: `.github/workflows/animation.yml`, dipicu manual
(`workflow_dispatch`) dari tab Actions di GitHub.

## Memicu

1. Commit asset video ke repo (mis. `videos/nama-video/01-voice/output/voice.mp3`).
2. Tab **Actions** → **animation** → **Run workflow**.
3. Isi `video` (nama folder di `videos/`) dan pilih `job`:
   `voice` (Aura TTS dari script), `words` (transcript),
   `render` (MP4), atau `check` (ready check).
4. Tunggu run hijau, unduh **artifact** di halaman run.
   Hasil juga ter-commit kembali ke repo (`[skip ci]`), jadi artifact
   kedaluwarsa tidak menghilangkan hasil.

## Batas yang jujur

- Repo private: menit runner dan storage artifact mengikuti plan akun;
  artifact punya masa simpan terbatas (default 90 hari).
- Runner standar tidak punya GPU; render memakai CPU headless Chrome.
- Model Whisper hidup di Actions cache, bukan di repo.
- Kunci ElevenLabs dan token Cloudflare hanya lewat Actions
  Secrets (`CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN`),
  tidak pernah di repo. Voice Aura hanya Inggris/Spanyol.
- Telemetry HyperFrames dimatikan di workflow
  (`HYPERFRAMES_NO_TELEMETRY=1`, `DO_NOT_TRACK=1`).

## Membaca kegagalan

Buka run yang merah, langkah yang gagal menunjukkan perintah persisnya
(`anim.py words/render/check`). Perbaiki di stage pemilik masalah,
commit, picu ulang. Jangan menambal di stage berikutnya.
