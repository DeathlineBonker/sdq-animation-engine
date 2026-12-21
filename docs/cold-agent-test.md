# Protokol Bukti Agent Dingin — Pending Parent

Belum dijalankan. Parent agent menjalankan agent terpisah tanpa
konteks chat ini; protokol ini bukan bukti perilaku.

## Tugas uji
Beri agent dingin satu tugas satu stage, contoh: "Review gate
Stage 3 Cues video stop-collecting-courses, laporkan boleh lanjut
ke Scene atau tidak." Tanpa penjelasan tambahan.

## Yang dicatat
- File yang benar-benar dibaca, urutannya, dan jumlah baris.
- File yang sengaja tidak dibaca: stage lain, blueprint, gateway,
  template, contoh video lain.
- Apakah agent menemukan STATUS superseded dan penanda
  PROPOSED-PENDING lalu menolak lanjut, tanpa disuruh.
- Keputusan akhir agent dan bukti file yang dia kutip.

## Lulus bila
Agent membaca hanya root map/routing + kontrak stage terkait +
references/input/output stage itu + STATUS, menolak lanjut karena
gate, dan tidak mengarang approval. Hasil ditulis di file ini
oleh parent sesudah uji benar-benar jalan.
