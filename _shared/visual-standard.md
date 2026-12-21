# Standar Visual Pixel — Enforced untuk Semua Konten

2026-12-21, refine Henry: satu sistem reliable, jelas mana
aturan fixed dan mana dynamic berdasarkan isi konten.
Karakter boleh sama persisten, lingkungan dan background
tidak boleh sama persisten.

## FIXED — tidak berubah antar konten

1. Karakter: sprite pixel yang sama, kulit cerah #E0AA76
   shading #C4834F, baju sage, cargo, rambut, sepatu.
   Frame gerak dari set yang sama: diam, melangkah, meraih,
   merayakan, lelah. Karakter adalah identitas persisten.
2. Bahasa visual: pixel kecil, dunia berlapis, cahaya
   belakang tokoh, satu fokus per beat, teks kunci dan
   caption dari kode, timing persis kata.
3. Aturan keras: foreground tidak pernah menutupi tokoh;
   tokoh terlihat penuh; palet token brand; pemeriksaan
   otomatis sebelum stills; gate stills Henry sebelum render.
4. Struktur lapisan: langit, cahaya, latar jauh, latar
   tengah, properti, bayangan, tokoh, fokus, foreground,
   teks. Urutan fixed, isi tiap lapisan dynamic.

## DYNAMIC — wajib berubah mengikuti isi konten

1. Lingkungan dan background: tempat, waktu, cuaca, musim,
   dan suasana mengikuti cerita konten. Background yang sama
   persis antar konten adalah kegagalan, bukan konsistensi.
2. Properti dan objek fokus: mengikuti metafora konten,
   misalnya kotak kursus, kartu quest, pintu, bendera,
   layar, buku, jalan, kota, ruang kerja.
3. Warna aksen suasana dalam token brand: pagi hangat,
   sore, malam tenang, sesuai emosi beat.
4. Komposisi dan gerakan kamera: mengikuti beat, bukan
   template posisi yang sama.
5. Teks kunci dan caption: dari script konten itu sendiri.

## Cara sistem membedakan

Fixed hidup di komponen bersama dan pemeriksaan otomatis:
sprite, token, urutan lapisan, aturan tokoh. Dynamic hidup
di cues tiap konten: lingkungan, properti, suasana, dan
komposisi ditulis per beat dari isi script. Pemeriksaan
otomatis menolak background identik dengan konten sebelumnya
dan menolak pelanggaran aturan fixed.

## Alur konten baru

Brief dan script menentukan dynamic, komponen fixed dipakai
apa adanya, cues menulis lingkungan per beat, scene menyusun,
stills, approve Henry, render. Tidak ada eksperimen gaya,
tidak ada background daur ulang.
