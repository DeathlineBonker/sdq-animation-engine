# Stage 5 Render — Kontrak

Satu kerja: scene tercek menjadi MP4 final yang ditonton penuh.
Manusia: tonton MP4 penuh dengan suara, approve final.
AI: catat masalah per detik, perbaiki di stage pemiliknya.
Mesin: render MP4 + salinan kecil, verifikasi FFprobe, commit.

## Inputs
| Sumber | File | Bagian | Kenapa |
|---|---|---|---|
| Stage 4 | `../04-scene/output/index.html` | seluruh file | scene yang diapprove |
| Stage 1 | `../01-voice/output/voice.mp3` | seluruh file | audio final |
| Aturan | `references/render-rules.md` | seluruh file | aturan output render |
| Platform | `../../../_shared/platform-specs.md` | seluruh file | ukuran dan fps |
| Status | `../../STATUS.md` | baris 4 Scene | gate sebelum render |

## Process
1. Mesin memvalidasi scene dan voice ada, STATUS Scene diapprove.
2. Mesin merender MP4 utama dan salinan kecil.
3. Mesin memverifikasi stream video dan audio dengan FFprobe.
4. Manusia menonton penuh di luar preview dengan suara.

## Outputs
| Artefak | Lokasi | Format |
|---|---|---|
| MP4 utama | `output/<slug>.mp4` | MP4 |
| Salinan kecil | `output/<slug>-phone.mp4` | MP4 lebar maks 720 |

## Checkpoint
| Sesudah langkah | Ditampilkan | Manusia memutuskan |
|---|---|---|
| 3 | MP4 final | approve / refine di stage pemilik masalah |

## Audit
| Cek | Lulus bila |
|---|---|
| Stream lengkap | ada video dan audio, durasi sesuai voice |
| Ditonton penuh | manusia menonton di luar preview dengan suara |
| Perbaikan benar | masalah diperbaiki di stage pemiliknya |

## Checklist gate (isi bukti, bukan klaim)
- [ ] Tes export kecil lulus sebelum render penuh
- [ ] MP4 final ditonton penuh dengan suara termasuk akhir
- [ ] Perbedaan preview vs MP4 dilaporkan titik pertamanya
- [ ] MP4 utama + salinan kecil ada; Henry approve final
