# Stage 1 Voice — Kontrak

Satu kerja: script yang diapprove menjadi voice yang diapprove.
Manusia: arah, approve script, dengar dan approve/refine voice.
AI: draft `input/script.md` + `input/performance.md`, refine bila diminta.
Mesin: TTS, log input persis, commit `output/voice.mp3`.

## Inputs
| Sumber | File | Bagian | Kenapa |
|---|---|---|---|
| Brief | `../../brief.md` | seluruh file | penonton, satu ide, durasi |
| Aturan | `references/voice-rules.md` | seluruh file | aturan TTS dan jeda |
| Bahan | `input/script.md` | seluruh file | naskah manusia yang diapprove |
| Bahan | `input/performance.md` | seluruh file | persis yang dibaca TTS |
| Status | `../../STATUS.md` | baris Brief/Script | gate sebelum job jalan |

## Process
1. AI menulis draft script dari brief; manusia approve di STATUS.md.
2. AI menulis performance dari script sesuai references/voice-rules.md.
3. Mesin memvalidasi performance ada, tidak kosong, tanpa catatan.
4. Mesin menjalankan TTS dan mencetak input persis di log job.
5. Mesin menulis `output/voice.mp3`; manusia mendengar penuh.

## Outputs
| Artefak | Lokasi | Format |
|---|---|---|
| Voice | `output/voice.mp3` | MP3 |

## Checkpoint
| Sesudah langkah | Ditampilkan | Manusia memutuskan |
|---|---|---|
| 1 | script.md | approve / refine teks |
| 5 | voice.mp3 | approve / refine jeda dan tempo |

## Audit
| Cek | Lulus bila |
|---|---|
| Input persis | log job sama persis dengan performance.md |
| Separation | script.md tidak pernah dibaca TTS |
| Kelengkapan | tidak ada baris hilang atau dobel |

## Checklist gate (isi bukti, bukan klaim)
- [ ] Script diapprove Henry sebelum TTS jalan
- [ ] Voice didengar penuh lawan script, tidak ada kata hilang/dobel
- [ ] Take terpilih dicatat; refine jeda/tempo bila ada
- [ ] Henry approve voice di STATUS.md sebelum Words
