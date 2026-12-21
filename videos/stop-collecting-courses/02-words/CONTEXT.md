# Stage 2 Words — Kontrak

Satu kerja: voice yang diapprove menjadi transcript bertiming tercek.
Manusia: baca transcript sambil dengar, approve atau minta betulkan.
AI: betulkan kata dan nama, jaga timing tetap dari mesin.
Mesin: transkripsi faster-whisper, tulis transcript + words.json.

## Inputs
| Sumber | File | Bagian | Kenapa |
|---|---|---|---|
| Stage 1 | `../01-voice/output/voice.mp3` | seluruh file | audio sumber timing |
| Aturan | `references/words-rules.md` | seluruh file | aturan cek transcript |
| Status | `../../STATUS.md` | baris 1 Voice | gate sebelum job jalan |

## Process
1. Mesin memvalidasi voice.mp3 ada dan STATUS Voice diapprove.
2. Mesin mentranskripsi dengan timing per kata.
3. Mesin menulis `output/transcript.md` dan `output/words.json`.
4. AI membetulkan kata/nama di transcript bila perlu.
5. Manusia mengecek sambil mendengar sebelum cues dibuat.

## Outputs
| Artefak | Lokasi | Format |
|---|---|---|
| Transcript | `output/transcript.md` | Markdown bertimestamp |
| Timing kata | `output/words.json` | JSON kata, start, end |

## Checkpoint
| Sesudah langkah | Ditampilkan | Manusia memutuskan |
|---|---|---|
| 3 | transcript.md | approve / betulkan kata dan timing |

## Audit
| Cek | Lulus bila |
|---|---|
| Timing urut | start tiap kata naik dan start < end |
| Separation | transcript manusia dan words.json mesin file terpisah |
| Sumber | timing dari voice.mp3 yang diapprove, bukan ditebak |

## Checklist gate (isi bukti, bukan klaim)
- [ ] Daftar kata ragu dan timing mencurigakan disajikan ke Henry
- [ ] Transcript dibaca sambil mendengar voice terpilih
- [ ] Nama dan istilah benar; timing tetap dari rekaman asli
- [ ] Henry approve words di STATUS.md sebelum Cues
