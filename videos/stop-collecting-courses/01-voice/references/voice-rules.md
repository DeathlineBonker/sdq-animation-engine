# Aturan Voice

- `input/script.md` naskah manusia; `input/performance.md` persis
  yang dibaca TTS. Dua file terpisah, tidak pernah digabung.
- performance.md tanpa judul, tanpa catatan, tanpa markdown hiasan.
  Isi file adalah input TTS apa adanya; log job mencetaknya persis.
- Aura tidak punya tag emosi atau SSML, dan Cloudflare tidak
  menyediakan parameter speed. Tempo dan jeda hanya dari tanda
  baca: koma dan titik jeda pendek, `...` jeda panjang, `. . .`
  jeda hening, strip jeda tambahan, tanda kutip penekanan,
  kalimat pendek terpisah untuk ritme.
- Speaker default luna, ganti hanya lewat AURA_SPEAKER.
- Script berubah berarti performance, voice, dan timing diulang.
- Cek manusia: dengar penuh, kata, pelafalan, tempo, baris
  hilang atau dobel.
