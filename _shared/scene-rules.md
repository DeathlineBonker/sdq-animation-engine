# Scene Rules (HyperFrames)

- Deterministik: semua yang terlihat adalah fungsi waktu timeline.
  Dilarang `Date.now()`, `Math.random()` tanpa seed, fetch jaringan,
  timer, dan repeat tak berujung.
- Timeline GSAP selalu paused dan terdaftar di `window.__timelines[id]`;
  renderer yang men-seek frame demi frame. Jangan `play()`.
- Elemen bertiming: `class="clip"` + `data-start` + `data-duration` (detik).
- Audio voice: satu elemen `<audio id="voice" src="assets/voice.mp3">`.
- GSAP dari `assets/gsap.min.js` lokal. Tidak ada CDN saat render.
- Teks layar minimal; caption per kata mengikuti `words.json`.
  Perubahan visual mendarat pada kata yang dimaksud di cues.
- Konten di dalam 90% action-safe; caption/teks kunci di 80% title-safe.
- Cek sebelum render: `python3 anim.py stills videos/<nama>` dan
  `npx hyperframes check videos/<nama>/04-scene/output`.
