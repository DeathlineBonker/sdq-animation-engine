# Stage 4 Scene — Kontrak

Satu kerja: cues yang diapprove menjadi scene deterministik tercek.
Manusia: lihat still frame tiap beat, approve atau refine.
AI: membangun scene dari cues mengikuti aturan bersama.
Mesin: build timing mekanis, cek HyperFrames, ambil stills.

## Inputs
| Sumber | File | Bagian | Kenapa |
|---|---|---|---|
| Stage 3 | `../03-cues/output/cues.md` | seluruh file | storyboard yang diapprove |
| Stage 2 | `../02-words/output/words.json` | seluruh file | timing caption dan beat |
| Stage 1 | `../01-voice/output/voice.mp3` | seluruh file | audio scene |
| Aturan | `references/scene-rules.md` | seluruh file | aturan stage ini |
| Aturan | `../../../_shared/scene-rules.md` | seluruh file | aturan HyperFrames canonical |
| Karakter | `../../../_shared/characters.md` | seluruh file | tokoh dan gaya bersama |
| Platform | `../../../_shared/platform-specs.md` | seluruh file | ukuran dan fps |
| Status | `../../STATUS.md` | baris 3 Cues | gate sebelum scene dibuat |

## Process
1. AI menulis komposisi di `output/index.html` dari cues.
2. Mesin membangun data timing dari words.json + cues.
3. Mesin menjalankan cek HyperFrames dan stills per beat.
4. Manusia mengecek still awal, tengah, akhir tiap beat.

## Outputs
| Artefak | Lokasi | Format |
|---|---|---|
| Scene | `output/index.html` | HTML HyperFrames |
| Konfigurasi | `output/hyperframes.json` | JSON |
| Still cek | `../05-render/output/stills/` | PNG per beat |

## Checkpoint
| Sesudah langkah | Ditampilkan | Manusia memutuskan |
|---|---|---|
| 3 | still frame per beat | approve / refine visual |

## Audit
| Cek | Lulus bila |
|---|---|
| Deterministik | tidak ada random, timer, atau fetch jaringan |
| Mendarat pada kata | perubahan visual pada kata pemicu cues |
| Terbaca | teks di zona aman, tidak tumpang tindih |

## Checklist gate (isi bukti, bukan klaim)
- [ ] Brand/karakter final, tanpa placeholder atau PROPOSED-PENDING
- [ ] Beat tersibuk dibaca: teks esensial terbaca, satu penekanan
- [ ] Uji ukuran kecil lulus; ruang caption dan karakter aman
- [ ] Preview bersuara direview; koreksi momen+kebutuhan+satu perubahan
