# Stage 3 Cues — Kontrak

Satu kerja: transcript tercek menjadi storyboard per beat yang diapprove.
Manusia: approve urutan, penekanan, dan ide visual.
AI: menulis cues dari words bertiming.
Mesin: validasi waktu beat di dalam durasi voice.

## Inputs
| Sumber | File | Bagian | Kenapa |
|---|---|---|---|
| Stage 2 | `../02-words/output/transcript.md` | seluruh file | kata yang diucapkan |
| Stage 2 | `../02-words/output/words.json` | seluruh file | waktu dan kata pemicu |
| Aturan | `references/cues-rules.md` | seluruh file | format storyboard |
| Karakter | `../../../_shared/characters.md` | seluruh file | tokoh dan elemen bersama |
| Status | `../../STATUS.md` | baris 2 Words | gate sebelum cues dibuat |

## Process
1. AI membagi transcript menjadi beat per ide visual.
2. AI menulis `output/cues.md` dengan waktu dari words.json.
3. Mesin memvalidasi waktu beat di dalam durasi voice.
4. Manusia approve urutan dan penekanan sebelum scene dibuat.

## Outputs
| Artefak | Lokasi | Format |
|---|---|---|
| Storyboard | `output/cues.md` | Markdown tabel per beat |

## Checkpoint
| Sesudah langkah | Ditampilkan | Manusia memutuskan |
|---|---|---|
| 2 | cues.md | approve / refine urutan dan penekanan |

## Audit
| Cek | Lulus bila |
|---|---|
| Waktu nyata | tiap beat mulai pada kata pemicu di words.json |
| Cakupan | beat menutup durasi voice tanpa celah besar |
| Spesifikasi | cues menyebut apa dan kapan, bukan cara kode |

## Checklist gate (isi bukti, bukan klaim)
- [ ] Metafora inti bekerja tanpa suara; momen kunci dan alur warna ada
- [ ] Tiap beat: frasa persis, tugas visual, posisi tercek di audio
- [ ] Compiled cues cocok semua; mismatch dilaporkan, bukan disembunyikan
- [ ] Henry review cues versi ini; approval versi lama tidak berlaku
