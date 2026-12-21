# Manusia Seperti Senjata — Three.js 15 beat

Video Bahasa Indonesia 1080×1920, 233,72 detik, dari blog post
"Manusia itu seperti senjata butuh perawatan dan medan pertempuran".
Kontrak: `~/workspace/your_files/kontrak-render-github-threejs-2026-12-21.md`
(disutujui Henry 2026-12-21 malam). Status: gate stills — render penuh dan
push GitHub hanya setelah Henry menilai stills.

## Isi

- `scene/index.html` — satu composition HyperFrames (`human-weapon-id`),
  15 scene Three.js sesuai storyboard, caption kata per kata dari naskah
  dengan timing voice (466 kata tertanam di file). Objek tiap beat
  menceritakan isi beat; gerakan deterministik dari waktu absolut
  (seekable), kamera/objek/partikel/cahaya bergerak terus.
- `scene/gsap.min.js`, `scene/three.module.js`, `scene/three.core.js` —
  library lokal, render tidak tergantung CDN.
- `package.json` — three, gsap, hyperframes versi terkunci rentang.
- `render-chunk.mjs` — render satu rentang detik untuk paralel.
- `stills/` + `contact-sheet.jpg` — bukti gate stills (frame tengah tiap beat).

Beat dan timing dari `../2026-12-21-human-weapon-long-id/storyboard.md`
dan `words.json`; voice `voice.mp3` di folder yang sama, tidak diubah.

## Render (setelah gate stills dibuka Henry)

Lokal (lambat, CPU saja):

```bash
npm install
npm run render
ffmpeg -i final-silent.mp4 -i ../2026-12-21-human-weapon-long-id/voice.mp3 \
  -c:v copy -c:a aac -shortest final.mp4
```

GitHub Actions (rencana kontrak): folder ini di-push ke repo public
`DeathlineBonker/sdq-animation-engine` sebagai `contents/human-weapon-id/`,
workflow matrix menjalankan `node render-chunk.mjs <mulai> <akhir> chunk-N.mp4`
per potongan beat, artifact diunduh, digabung:

```bash
ffmpeg -f concat -safe 0 -i chunks.txt -c copy final-silent.mp4
ffmpeg -i final-silent.mp4 -i voice.mp3 -c:v copy -c:a aac -shortest final.mp4
```

Catatan: connector GitHub tidak bisa menulis `.github/workflows/*`;
workflow dipasang sekali lewat Chrome Henry. Repo public — hanya konten
promosi publik, tidak ada secret.

## Cek stills ulang

Sajikan folder ini lewat HTTP lokal lalu screenshot
`scene/index.html?t=<detik>&still=1` dengan headless Chrome
(window 540×960). Parameter `t` me-render frame pada detik itu.
