# Blueprint & Experiment Log — Studio Animasi ICM

Dokumen ini satu-satunya source of truth (SOT) eksperimen studio
animasi Henry. Dua salinan yang selalu identik:

1. Repo: `DeathlineBonker/sdq-animation-workspace` file `BLUEPRINT.md`
   (tempat kerja resmi; semua asset dan keputusan hidup di repo).
2. Mirror chat: `your_files/blueprint-studio-animasi.md` di workspace
   Muse, untuk dibaca/dipin Henry di chat.

Aturan sync dua arah: setiap perubahan blueprint ditulis ke kedua
salinan dalam batch yang sama, lalu hash keduanya dibandingkan.
Kalau beda, versi repo yang menang dan mirror ditimpa. Blueprint
diperbarui setiap ada hasil eksperimen, keputusan, atau kegagalan
baru — bukan di akhir proyek.

Terakhir diperbarui: 2026-12-21.

## Tujuan

Memproduksi animasi beneran (bukan slide teks) dengan workflow lima
stage Clief Notes, semua asset persist di repo GitHub, computing di
GitHub Actions, dan setiap stage berhenti untuk review/refine Henry.

## Metodologi (Clief Notes, terverifikasi 2026-12-21)

Brief/script direview sebelum Stage 1, lalu berurutan:

1. **Voice** `01-voice/` — script disetujui jadi `voice.mp3`,
   didengar penuh melawan script.
2. **Words** `02-words/` — audio jadi `transcript.md` +
   `words.json` timing per kata; timing ini sumber kebenaran caption.
3. **Cues** `03-cues/` — storyboard per beat dari frasa bertiming:
   waktu, kata pemicu, adegan, aksi, kamera, transisi, teks layar.
   Diapprove sebelum scene.
4. **Scene** `04-scene/` — adegan deterministik; still frame
   awal/tengah/akhir tiap beat dicek, perubahan visual harus
   mendarat pada kata yang dimaksud.
5. **Render** `05-render/` — MP4 + salinan phone, ditonton penuh
   dengan suara; masalah dicatat per detik, diperbaiki di stage
   pemiliknya.

ICM exact (restruktur 2026-12-21, Henry): Layer 0 AGENTS.md peta,
Layer 1 CONTEXT.md routing, Layer 2 CONTEXT.md kontrak per stage
(Inputs bagian persis/Process/Outputs/Checkpoint/Audit), Layer 3
references/ + `_shared/` aturan pabrik, Layer 4 input/ bahan dan
output/ hasil per stage. Manusia memastikan aturan/workflow dan
mereview output tiap stage; AI menulis draft/scene; mesin job,
validasi, pindah file, sync. Struktur folder lama dihapus total,
satu sistem, tidak ada alias.

## Keputusan yang sudah diambil

- Repo private `DeathlineBonker/sdq-animation-workspace` adalah
  tempat kerja. Salinan lokal agent hanya staging; yang tidak
  ter-commit dianggap belum ada.
- Scene/render: HyperFrames (HTML/CSS/GSAP, headless Chrome +
  FFmpeg) di GitHub Actions. Pilihan alat kita, bukan ajaran Skool.
  Remotion = rute lama/alternatif Skool; canvas buatan tangan
  ditolak; Sculta bukan alat video; renderer GPU/native ditolak
  untuk Actions tanpa GPU.
- Voice Inggris: Cloudflare Workers AI Deepgram Aura-2 (gratis
  ±3.600 karakter/hari dari alokasi 10.000 neurons). Aura tidak
  bisa Bahasa Indonesia; konten Indonesia = rekaman Henry atau
  layanan TTS Indonesia (ElevenLabs opsional, dormant).
- Words: faster-whisper di Actions, model di cache, bukan di repo.
- Workflow manual per job (`voice`/`words`/`stills`/`render`/
  `check`), tidak pernah semua stage sekaligus, tidak jalan saat
  push. Hasil commit kembali ke repo; artifact hanya salinan unduh.
- Repo tetap private. Public memberi runner 4 CPU/16 GB gratis
  (private 2 CPU/8 GB + kuota), tapi semua asset ikut public.
  Pisah repo mesin public hanya bila bottleneck terbukti dengan
  angka, dan tidak untuk numpang computing asset private.
- Contract sebelum eksekusi: file persis + alasan, approve Henry,
  eksekusi di dalam scope; tambahan = berhenti, contract revisi.

## Yang bekerja (terbukti)

- Fondasi 37 file + contoh: Actions run #1 render hijau 1m51s
  (install FFmpeg 1m02s, render 21s), artifact 526 KB, hasil
  commit kembali sebagai LFS pointer. (2026-12-21)
- Push teks lewat konektor GitHub; upload workflow/biner lewat
  Chrome Henry; commit-back Actions menyimpan biner ke LFS.
- Timing caption/beat dibangkitkan mekanis dari `words.json` +
  `cues.md` oleh `_tools/build_scene.py`; test 5/5 hijau.
- Stills diambil per beat (awal/tengah/akhir) dari cues.

## Yang gagal / ditolak (jangan diulang)

- Sample 6 detik cuma judul + caption: bukti pipa, bukan animasi.
  Henry menolak standar itu. Template scene lama hardcoded 6 detik
  dengan timing dibakar manual — akar masalahnya.
- Upload biner lewat web GitHub menyimpan file biasa, bukan LFS,
  meski `.gitattributes` menandai LFS. Jalur LFS yang terbukti:
  commit-back dari Actions.
- Konektor GitHub tidak bisa membuat repo (403) dan tidak bisa
  menulis workflow; dua hal itu lewat Chrome Henry.
- HyperFrames lokal di mesin Muse menolak cache group-writable;
  bukti visual template baru menunggu Actions.
- Chrome extension pernah terbaca Connected di layar Henry tapi
  offline di sisi Muse; bug dilaporkan 2026-12-21.
- Run #2 (job voice pilot) queued beberapa menit tanpa sebab
  terlihat dari daftar run; penyebab harus dibaca dari halaman run,
  bukan ditebak. Preflight kuota/secret belum ada — itu lubangnya.

## Cara kerja yang direfine (target berikutnya)

Kecepatan: cache instalasi Actions (FFmpeg), kerja paralel untuk
stage yang tidak saling tergantung, API/konektor menggantikan klik
Chrome sesudah setup sekali, draft render resolusi rendah untuk
review dan final hanya sekali.

Kontrol: preflight sebelum job (secret ada, kuota cukup, stage
sebelumnya diapprove di STATUS.md), validasi mekanis (timing vs
words.json, beat menutup durasi, FFprobe), dashboard status satu
file di repo.

Kualitas: perpustakaan rig karakter/gerakan bersama, storyboard
bergambar per beat sebelum scene, loop kritik visual agent terhadap
contact sheet sebelum ditunjukkan ke Henry.

Prioritas batch perbaikan berikutnya: (1) cache Actions,
(2) preflight + dashboard status, (3) rig karakter bersama.

## Status eksperimen sekarang

- Arsitektur dua repo (Henry, 2026-12-21): `sdq-animation-engine`
  PUBLIC = mesin + semua video publik (promosi/personal branding),
  runner 4 CPU gratis tanpa batas menit. `sdq-animation-workspace`
  private = asset belum terbit/klien + blueprint. Secret tidak
  pernah masuk repo mana pun.
- Pilot `stop-collecting-courses`: voice Aura jadi 28,7 detik di
  repo public, menunggu gate Stage 1 Henry, lalu words, cues,
  scene + stills, draft, final.
- Raw footage mode belum ada; contract terpisah bila Henry memilih.
- Brand/karakter final dari setup questionnaire Henry 2026-12-21 (lihat bawah).
- Kuota Actions private terbaca: 941 menit periode ini, budget $0
  Usage blocked; run private queued 26+ menit, cancel ditolak
  GitHub 3x. Itu alasan pindah repo public.

## Log eksperimen

| Tanggal | Eksperimen | Hasil | Keputusan |
|---|---|---|---|
| 2026-12-21 | Audit Clief Notes Module 1 + Quick Reference | 5 stage terverifikasi | Ikuti persis, repo RinDig bukan sumber stage |
| 2026-12-21 | Riset HyperFrames vs Remotion vs canvas vs native | HyperFrames paling pas untuk Actions + agent | Pakai HyperFrames Stage 4-5 |
| 2026-12-21 | Fondasi 37 file + render contoh di Actions | Hijau 1m51s, artifact + LFS commit-back | Pipa terbukti, standar visual ditolak |
| 2026-12-21 | Audit setup vs workflow | 6 lubang: template caption, cues tipis, stills tetap, status tak di disk, tanpa rig, draft=final | Contract perbaikan dieksekusi, test 5/5 |
| 2026-12-21 | Pilot Inggris voice Aura di repo private | Queued 26+ menit, kuota habis budget $0 | Pindah repo public khusus mesin |
| 2026-12-21 | Repo public sdq-animation-engine + voice | Job langsung jalan, 401 salah transkripsi secret, token di-roll, sukses 1m9s, voice 28,7s LFS | Gate Stage 1 Henry; secret disalin = titik gagal berulang |

| 2026-12-21 | Research Space kolaborasi + Fase 0+1 | Doable: Worker gateway pemegang secret, GitHub Actions mesin, Space papan stage; Telegram pintu berikutnya | Contract gateway dieksekusi |

| 2026-12-21 | Restruktur ICM exact satu sistem | Stage 01-voice..05-render, CONTEXT/references/input/output tiap stage di template+pilot+contoh, gate STATUS dibaca mesin, artifact workflow semua output | Struktur lama dihapus; Space dan workflow install menyusul di permukaan Henry |
| 2026-12-21 | Perbaikan Cues/Scene cara Jake | Cues prosa metafora+filosofi+momen kunci+alur warna, compiled-cues.json dari words.json mismatch nol, scene tokoh besar satu penekanan per beat | Stills+preview bersuara untuk review Henry sebelum render final |

## Keputusan setup & E2E 2026-12-21 (Henry)

- Setup questionnaire akhirnya dijalankan (sebelumnya tidak pernah;
  agent lanjut produksi di atas placeholder — kesalahan diakui).
  Jawaban Henry: penonton vibe coder, business owner, personal
  brand, orang tertarik AI, remote worker/VA menaikkan skill
  teknis dan non-teknis, belajar dan sharing bersama. Hasil kecil
  tiap video: insight AI automation, teknologi bijak, sisi
  negatif teknologi yang jarang dibahas. Inggris dulu (TTS
  Cloudflare hanya Inggris), setup per project. Vertikal Reels/
  TikTok, caption per kata selalu, satu font sans tebal terbaca.
- Art style final pilihan Henry sesudah research opsi (gouache,
  paper cut-out, pixel art, flat vector, watercolor): gouache
  kertas hangat dengan disiplin gerak paper cut-out berlapis.
  Dunia krem kertas #FBF9F5, linen #F4F0E8, tinta #1C1A18, sage
  kering #3F5244, sage lembut #7C9282, grain kertas, cahaya pagi,
  bentuk organik membulat. Latar terang, bukan navy gelap; pilot
  navy dinyatakan salah dunia warna. Token dari Drive Branding
  Design.md + Master Brand Bible, referensi banner komunitas dan
  cover classroom staging.
- Karakter utama manusia kulit sawo matang, celana cargo panjang,
  atasan casual, konsisten semua video. Member komunitas manusia
  beragam, BUKAN ikan; tambak hanya motif brand di latar dan
  penutup loop SDQ menjadi Self Dev Quest, bukan identitas member
  dan bukan tokoh. Versi ikan sebagai tokoh sempat ditulis lalu
  digugurkan Henry 2026-12-21 ("kamu senang disamakan dengan
  ikan?"). Penutup loop satu aset dipakai berulang.
- Machine brand gate: `anim.py` menolak build/stills/render bila
  `_shared/brand.md` atau `characters.md` mengandung placeholder/
  belum ditentukan/PROPOSED-PENDING; tes membuktikan penolakan.
  Gate STATUS per stage tetap terpisah. Prasyarat manusia yang
  belum selesai = mustahil lanjut, agent wajib berhenti dan bilang.
- Cues: approval tabel storyboard lama dinyatakan superseded,
  cues format Jake (metafora inti, filosofi visual, momen kunci,
  alur warna, beat prosa ID+frasa+tugas visual, compiled-cues
  mismatch dilaporkan) direview ulang. Versi ikan digugurkan,
  versi final manusia komunitas diapprove Henry 2026-12-21:
  sendirian menimbun course di kamar, masuk komunitas disambut
  manusia, jalur quest jelas, selesai dirayakan, quest berikutnya
  menunggu; tambak motif latar/penutup saja.
- Audit E2E vs Clief Notes 2026-12-21 jujur: enforcement baru
  sekitar 10-20% sebelum refine (setup 0%, Voice 60%, Words 70%,
  Cues 50%, Scene 40%, Render 30%, bukti agent dingin 0%).
  Refine: questionnaire, brand gate mesin, brief terkunci,
  checklist gate per stage diisi bukti (dengar penuh, kata ragu,
  gate beat, beat tersibuk + ukuran kecil, tes export kecil +
  tonton penuh), trigger setup/status, protokol cold-agent
  (bukti agent dingin masih terutang). Produksi berhenti sampai
  prasyarat selesai; approval versi lama tidak berlaku versi baru.
- Scene gouache dibangun ulang dari cues manusia komunitas
  diapprove; stills + preview bersuara untuk review Henry,
  render final tetap digerbang approve Scene.

## Koreksi standar 2026-12-21: pixel, bukan gouache
Semua penyebutan gouache di atas superseded. Standar final:
_shared/visual-standard.md — fixed karakter sprite dan aturan,
dynamic lingkungan/background per konten, tanpa pond,
fokus konten. Beat pixel v9 disetujui Henry.
