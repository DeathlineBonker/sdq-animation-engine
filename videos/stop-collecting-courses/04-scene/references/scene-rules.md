# Aturan Stage Scene

Aturan HyperFrames canonical ada di `_shared/scene-rules.md`
di root workspace; file ini hanya aturan stage ini, tidak
menduplikasi aturan canonical.

- Scene dibangun dari cues yang sudah direview; timing dihitung
  mekanis dari `../03-cues/output/compiled-cues.json` dan
  words.json oleh `_tools/build_scene.py`, tidak dibakar manual
  dan tidak digeser pakai perasaan.
- Tokoh besar mengisi frame; satu penekanan jelas dalam satu
  waktu. Ruang caption di bawah dan teks kunci di atas disisakan,
  tidak ditimpa tokoh atau elemen.
- Alur warna dan momen kunci mengikuti cues; fakta dikunci,
  tidak mengarang detail di luar script.
- Mute test dan uji ukuran kecil: beat tersibuk harus terbaca
  di still dan di ukuran ponsel sebelum render.
- Still frame diambil di awal, tengah, akhir tiap beat, dan
  preview bersuara direview manusia sebelum render final.
- Koreksi diarahkan: teks tertutup = ubah layout scene;
  penekanan datang kepagian = periksa timing cue. Koreksi
  menyebut momen + kebutuhan penonton + satu perubahan.
- Karakter dan elemen bersama dari `_shared/characters.md`;
  gaya tidak didefinisikan ulang per video.
- Asset staging render di `output/assets/` disiapkan mesin dari
  voice stage 1 dan GSAP lokal; bukan sumber kebenaran.
