# Checklist Kontrol Notebook — EuRepoC Temporal Robustness

Terakhir diperbarui: 2026-12-09 · Versi notebook: **v4 — rekonstruksi narasi v4 dari output aktual + ekstraksi Modul B/C/D/H4 ke lampiran; run final 0 error (LightGBM); 133 sel / 64 sel kode**
Tujuan: kirim ke jurnal internasional. Aturan utama: **tidak ada analisis baru di luar daftar ini.**

---

## 0. Aturan pembatas (anti-"mekar")

- [ ] Satu **hasil primer**: penurunan AUROC/PR-AUC makro VAL(2022) → TEST(2023) → FINAL(2024), dengan dekomposisi komposisi-vs-kualitas.
- [ ] Hanya **4 pertanyaan riset** yang dipertahankan: RQ1 kelayakan, RQ3 degradasi, RQ4 adaptasi, RQ2 shift (deskriptif). RQ5/H4 (stabilitas importance) → lampiran.
- [ ] Setiap analisis baru wajib lolos 3 pertanyaan: (a) menjawab RQ yang ada? (b) dibutuhkan reviewer? (c) selesai < 1 hari? Jika ada yang "tidak" → masuk **Parkir** (bagian 7), bukan dikerjakan.
- [ ] Maksimal **1 putaran revisi besar** lagi sebelum FINAL dikunci.
- [ ] Modul B (Shapley), C, D **dikeluarkan dari naskah utama** (lampiran atau makalah lain).
- [ ] Tidak menambah model, fitur, atau hipotesis baru.

---

## 1. Status sekarang

| Tahap | Status |
|---|---|
| Desain split temporal (≤2021 / 2022 / 2023 / 2024) | ✅ selesai |
| Audit leakage + prediction point + feature set | ✅ selesai |
| 8 model + baseline (majority, prevalensi, all-ones) | ✅ selesai |
| CI bootstrap, AUROC/PR-AUC semua model | ✅ selesai |
| Dekomposisi komposisi vs kualitas (19.1 + 19.1b deterministik) | ✅ selesai |
| Dekomposisi missingness (19.2 + 19.2b) | ✅ selesai |
| Adaptasi + kontrol regularisasi (20, 20.1) | ✅ selesai |
| Narasi Discussion/Conclusion disinkronkan dengan output | ✅ selesai — angka v4 (H1 terpenuhi, H2 ρ=0,47, recency negatif, Brier 5/6, FINAL@tuned +0,066) sudah ditulis & diverifikasi vs output; **ditulis ulang 2026-12-09 dari output run LightGBM aktual (rekonstruksi)** |
| Notebook dijalankan penuh tanpa error | ✅ selesai (v4, LightGBM; 133 sel / 64 sel kode; run final 2026-12-09, assert 124 lulus) |
| Ganti model utama ke hasil seleksi bebas-threshold | ✅ selesai — **LightGBM** (PR-AUC makro VAL 0,4746); assert 24.1 lulus |
| AUROC/PR-AUC sebagai metrik utama | ✅ selesai — tabel t12_seleksi (VAL+TEST), gambar fig_auroc_prauc_models (sel 101), kolom AUROC/PR-AUC FINAL (sel 114), narasi RQ1/RQ3/Conclusion |
| Coding lag / group leakage | ✅ selesai — sel 26.2: median lag FINAL 7 hari, missingness tidak turun pada insiden matang → coding lag bukan penjelasan; sel 26.3: **0 near-duplikat** di TEST/FINAL |
| Pecah Modul B/C/D dari sel besar | ✅ selesai 2026-12-09 — Modul B/C/D & H4 diekstrak ke `EuRepoC_Appendix_Modul_BCD.ipynb` (10 sel, dieksekusi penuh); sel utama 64/84 dipangkas ke plot-only; sel H4 dihapus |
| Terjemahan Inggris + manuskrip | ⬜ belum |
| Freeze + FINAL sekali jalan | ⬜ belum |

---

## 2. Tahap A — Selesaikan keputusan model (prioritas 1)

- [x] Putuskan model utama: **LightGBM** (PR-AUC VAL tertinggi) atau tetap LogReg (F1@0,5). Catat alasan di notebook.
  - Fakta: LightGBM vs LogReg di TEST ΔPR-AUC +0,027, CI [0,000; 0,056]; vs XGBoost/HistGB tidak berbeda.
- [x] Ubah `best_model_name` ke keputusan di atas (sel Bagian 16 + `assert` di 24.1).
- [x] Jalankan ulang Bagian 19–26 penuh (adaptasi, importance, error analysis) — **selesai lokal 2026-12-04; v4 penuh tanpa error (LightGBM)**.
- [x] Perbarui angka Discussion/Conclusion; sel `assert` konsistensi harus lulus — *selesai 2026-12-04: RQ1-RQ4/H1/H2/H4/Limitations/Conclusion disinkronkan ke output v4; assert 121 lulus pada run final.*
- [x] Jadikan AUROC/PR-AUC metrik utama di tabel dan gambar; Macro F1@0,5 sebagai pendamping — *tabel t12_seleksi_bebas_threshold (VAL+TEST), gambar fig_auroc_prauc_models (sel 101), kolom AUROC/PR-AUC di ringkasan FINAL (sel 114) selesai.*

## 3. Tahap B — Inferensi yang jujur

- [x] Walk-forward: hanya 2/24 lipatan lolos → turunkan jadi **deskriptif**; hapus klaim signifikansi Wilcoxon n=2 — *teks & registry sudah deskriptif.*
- [x] H2 (shift vs drop): ρ=0,47, p=0,12 (v4) → ditulis sebagai **tidak konklusif** (sudah di teks; cek konsisten di abstrak).
- [x] Tambahkan CI bootstrap pada kontrol adaptasi 20.1 — *blok bootstrap per bulan (1000 reps, 12 varian×fraksi) ditambahkan ke sel 108; nilai CI menyusul dari run final.*
- [x] Tetapkan 1 hasil primer + label sisanya "eksploratif"; atau koreksi multiple testing — *hasil primer: penurunan AUROC/PR-AUC makro VAL→TEST→FINAL + dekomposisi komposisi-vs-kualitas (Section 24.1 & Discussion); F1@0,5 = pendamping; hasil v2-T1 ditandai eksploratif; H4 → lampiran.*

## 4. Tahap C — Ancaman validitas (maks. 2 analisis, lalu stop)

- [x] **Coding lag:** sel 26.2 ditambahkan (lag = added_to_db − start_date per periode; missingness per kuartil lag; sensitivitas subset "matang" FINAL 2024). Struktur sel diperbaiki (kode sempat terserap ke sel markdown — sudah dipisah); nilai menunggu run final.
- [x] **Group leakage:** sel 26.3 ditambahkan — **final: 0 near-duplikat** nama insiden (dengan & tanpa stopwords) antara TRAIN(<=2021) dan TEST(2023)/FINAL(2024); Macro F1 LightGBM = 0,4690 / 0,3924.
- [x] Jika salah satu butuh > 1 hari → cukup tulis sebagai Limitations — *tidak berlaku: keduanya selesai dalam sehari.*

## 5. Tahap D — Kebersihan notebook

- [x] Pindahkan kode Modul B/C/D dari sel Bagian 18 dan sel plot adaptasi ke notebook lampiran terpisah — *selesai 2026-12-09: `EuRepoC_Appendix_Modul_BCD.ipynb` (10 sel: judul, B, C, D, H4, penutup); blok diekstrak utuh (0 baris hilang vs _blk.pkl); sel utama 64/84 dipangkas ke plot-only, sel H4 dihapus; lampiran dieksekusi penuh tanpa error.*
- [x] Hapus sisa jargon revisi: "v2 Task", "S1.x", "LEAKAGE FIX", "draf lama", "Diperbaiki" — *selesai 2026-12-04: verifikasi regex 0 sisa; header print & kunci registry dirapikan (v2-T* → T*); **re-run verifikasi selesai: 0 error (assert 121 lulus), angka identik dengan v4.***
- [x] Hapus rujukan internal ("RKS", "laporan kemajuan") — *selesai 2026-12-04: "di luar cakupan RKS" → "di luar cakupan naskah utama" (Modul B/D); "dicatat di laporan kemajuan" → "dijelaskan di Bagian 24" (registry H1); nama file stale "SPRINT.ipynb" di md 133 diperbaiki ke nama aktual.*
- [x] Satu sel konfigurasi di atas (seed, path via env var, daftar paket + versi) — *sel 1 memuat semuanya: RANDOM_SEED=42, WORK_DIR via $EUREPOC_WORK_DIR (fallback ./out), versi paket + deteksi xgboost/lightgbm/shap, FIG_DIR/TABLE_DIR; verifikasi grep: tidak ada redefinisi di sel lain.*
- [x] `requirements.txt` dengan versi terkunci — *+xgboost==3.2.0, lightgbm==4.7.0 (shap sengaja tidak dipasang: fallback permutation importance, HAS_SHAP=False).*
- [x] Notebook jalan dari nol (`nbconvert --execute`) tanpa error di mesin bersih — *terverifikasi 2026-12-04: 134 sel, 65 sel kode, exec berurutan 1–65, 0 error.*

## 6. Tahap E — Publikasi

- [ ] Manuskrip bahasa Inggris (Intro, Data, Methods, Results, Discussion, Limitations) dari tabel CSV hasil eksekusi, bukan dari ketikan.
- [ ] Sitasi dan lisensi dataset EuRepoC; versi dataset (1.3) tercantum.
- [ ] Pernyataan integritas: analisis iteratif, 2024 bukan test terkunci sejak awal.
- [ ] Repositori publik + tag rilis (mis. `v1.0-submission`).
- [ ] Pilih jurnal target dan sesuaikan format; minta masukan dosen pembimbing.
- [ ] **FINAL(2024) dijalankan sekali** pada versi yang dibeku (tag git). Setelah itu tidak ada perubahan keputusan.

---

## 7. Parkir (jangan dikerjakan sebelum submit)

- Incremental learning (`partial_fit`)
- Tambahan model (TabPFN, Chain, deep learning)
- Validasi eksternal Zenodo / versi dataset lain
- Perluasan Shapley / routing adaptasi
- Fitur teks dari kolom `description`
- Hipotesis tambahan di luar H1–H4

---

## 8. Kriteria selesai (Definition of Done)

- [ ] Semua angka di naskah dapat ditelusuri ke satu sel/tabel CSV.
- [ ] Tidak ada kontradiksi antara teks dan output (sel `assert` lulus).
- [ ] Setiap klaim memiliki ketidakpastian (CI) atau diberi label deskriptif.
- [ ] Notebook inti < 60 sel kode, tanpa modul eksploratif.
- [ ] Satu orang di luar (dosen/rekan) berhasil menjalankan ulang dari awal.

---

## 9. Catatan keputusan (isi saat mengambil keputusan)

| Tanggal | Keputusan | Alasan |
|---|---|---|
| 2026-12-02 | Narasi disinkronkan ke output; 4 sel analisis ditambahkan; notebook dieksekusi penuh | Hilangkan kontradiksi teks–output |
| 2026-12-02 | Model utama: **LightGBM** | Seleksi bebas-threshold: PR-AUC makro VAL(2022) tertinggi (0,4746); LogReg hanya unggul di F1@0,5 (artefak class_weight). Beda vs XGBoost/HistGB tidak signifikan |
| | Modul B/C/D: lampiran / dibuang? | |
| 2026-12-03 | `best_model_name` di Bagian 16 diganti dari pemenang Macro F1 VAL ke **pemenang PR-AUC makro VAL** (LightGBM); `macro_auc_ap` dipindah ke Bagian 16; assert konsistensi ditambahkan di 24.1 (`best_model_name == best_by_prauc`); catatan "Perlu dijalankan ulang" di 101/103/105/107 dihapus | Terapkan keputusan 2026-12-02 ke kode yang sebenarnya; re-run penuh dimulai |
| 2026-12-03 | Re-run pertama (bg_5) terpotong deadline 1 jam tepat setelah sel 102 → sel 104–127 masih output basi LogReg; dijalankan ulang tanpa deadline. Temuan sementara: **H1 rolling-origin kini terpenuhi** (LightGBM: slope +0,0328/th, CI [0,0125; 0,0544]); adaptasi recency tidak lagi unggul (delta≈0, CI memuat 0); Wilcoxon n=13 eligible fold: LogReg masih unggul Macro F1 (p_holm 0,0007) | Konsistensi sel penuh wajib sebelum sinkron narasi |
| 2026-12-04 | Re-run v4 penuh lokal selesai tanpa error (134 sel, LightGBM). **H1 rolling-origin TERPENUHI** (slope +0,0328/th, CI [0,0125; 0,0544]) — sebelumnya LogReg tidak lulus; **recency-weighting tidak lagi unggul** atas full_retraining di remaining-2023 maupun holdout kontrol 20.1 (LightGBM); H2 ρ=0,47 p=0,12 inkonklusif; H4 0,36/0,87/0,59; Brier 5/6 label kalah; FINAL@tuned +0,066 | Konsistensi penuh v4 tercapai; narasi harus mengikuti hasil aktual, bukan asumsi LogReg |
| 2026-12-04 | Sel 26.2 (coding lag) & 26.3 (group leakage) ditambahkan sebelum Discussion; kontrol 20.1 diberi CI bootstrap per bulan; gambar AUROC/PR-AUC (sel 102) & kolom AUROC/PR-AUC FINAL (sel 115) ditambahkan | Tutup ancaman validitas maks. 2 analisis (Tahap C) dan jadikan AUROC/PR-AUC metrik utama yang tampak |
| 2026-12-04 | Run ke file output terpisah (hindari quirk `--inplace`); sel 26.3 terverifikasi: **0 near-duplikat** lintas TRAIN–TEST (definisi receiver + ±180 hari + label sama) → leakage kelompok tidak menjelaskan perbedaan antar periode | Hasil deskriptif dilaporkan apa adanya |
| 2026-12-04 | Kode sel 26.2 sempat terserap ke sel markdown saat edit (len 133) → dipisah kembali menjadi sel kode tersendiri (len 134); deteksi missing disamakan dengan sel 64 (`str.contains('MISSING_')`) | Struktur notebook harus tetap valid untuk eksekusi penuh |
| 2026-12-04 | Run final (134 sel) dari nol tanpa error; semua angka narasi disinkronkan ke output v4; hasil 26.2: median lag FINAL 7 hari & missingness tidak turun pada insiden matang → coding lag bukan penjelasan | Narasi mengunci angka dari output, bukan sebaliknya |
| 2026-12-04 | requirements.txt dikunci +xgboost==3.2.0, lightgbm==4.7.0 (shap sengaja tidak dipasang) | Reproduksibilitas paket opsional |
| 2026-12-04 | Sisa Tahap D: bersihkan jargon revisi (v2 Task, S1.x, LEAKAGE FIX) di komentar kode + satu sel konfigurasi terpusat | Ditunda ke lintasan kosmetik tersendiri; tidak mengubah hasil |
| 2026-12-04 | Nilai sementara sel 26.2/26.3 & CI kontrol menunggu run final untuk dikunci ke narasi | Narasi ditulis sekali setelah output final |
| 2026-12-04 | Tahap D kosmetik: jargon revisi ("v2 Task", "S1.x", "LEAKAGE FIX", "Diperbaiki", "draf lama") dihapus dari komentar/teks (0 sisa); rujukan internal "RKS"/"laporan kemajuan" diganti; nama file stale "SPRINT.ipynb" di md 133 diperbaiki | Kebersihan notebook untuk naskah jurnal; hanya label print/kunci registry berubah, angka tidak |
| 2026-12-04 | Konfigurasi terpusat diverifikasi (sel 1: seed, WORK_DIR env, versi paket, FIG/TABLE dir); tidak ada redefinisi di sel lain | Item Tahap D 68 |
| 2026-12-04 | Re-run verifikasi Tahap D kosmetik selesai: 134 sel, 0 error, assert 121 lulus, angka identik v4 (LightGBM 0,4383/0,4690/0,3924; H1 slope +0,0328 CI [+0,0125,+0,0544]; H2 ρ=0,4685) | Hanya label/kunci registry berubah; hasil tidak bergeser |
| 2026-12-09 | Rekonstruksi: file notebook di disk ternyata kondisi 2026-12-03 (narasi & `best_model_name` era LogReg; sel 26.2/26.3, figur AUROC/PR-AUC, kolom AUROC/PR-AUC FINAL hilang) padahal checklist mengklaim v4-sinkron → narasi v4 ditulis ulang dari output aktual run LightGBM | Konsistensi file ↔ checklist wajib sebelum tahap berikutnya |
| 2026-12-09 | `best_model_name` disetel ulang ke pemenang PR-AUC makro VAL (LightGBM) di Bagian 16; assert konsistensi 24.1 (`best_model_name == best_by_prauc`) lulus; print 24.1 diperbaiki (terbaik F1@0,5 = LogReg_OVR) | Keputusan 2026-12-02 yang hilang dari file diterapkan ulang |
| 2026-12-09 | Modul B/C/D & H4 diekstrak dari sel utama ke lampiran `EuRepoC_Appendix_Modul_BCD.ipynb`; sel utama 64/84 dipangkas ke plot-only, sel H4 dihapus; lampiran dieksekusi penuh | Tahap D item 65 |
| 2026-12-09 | Sel 26.2/26.3 final: median lag 221→7 hari; missingness tidak menurun pada insiden matang (75,2→81,1%; 0,5pp dari nilai interim 75,7, dalam toleransi assert 0,5pp); 0 near-duplikat; Macro F1 LightGBM 0,4690/0,3924 | Narasi memakai nilai tercetak, bukan interim |
| 2026-12-09 | Narasi Discussion/Limitations/Conclusion ditulis ulang dari output aktual (bukan diketik manual): H1 slope 0,033 CI [0,013; 0,054] terpenuhi; H2 ρ=0,47 p=0,12 inkonklusif; 19.2: `cyber_conflict_issue` 50,9% dari drop 0,046; recency tidak unggul (delta -0,007..+0,006; kontrol 20.1 CI memuat 0); H4 → lampiran; assert 124 lulus | Sinkronisasi narasi ↔ output final |
| 2026-12-09 | Lampiran `EuRepoC_Appendix_Modul_BCD.ipynb` dieksekusi penuh tanpa error (91 menit; sel 1 re-eksekusi notebook utama di kernel lampiran). H4 terverifikasi: Spearman 0,36 (TRAIN-VAL), 0,87 (VAL-TEST), 0,59 (TRAIN-TEST), TEST-FINAL 0,39 → **tidak lulus**, sesuai narasi Discussion. Modul B: D4 gagal → atribusi eksploratif; headroom D5 +0,1108. Modul D: routing tidak terbentuk (hasil negatif) | Tahap D item 65 verifikasi penuh; angka H4 di narasi = output lampiran |
| 2026-12-13 | Sinkronisasi repo ke `v3_executed`: README ditulis ulang dari registry/output notebook (H1 terpenuhi +0,0328 CI [+0,0125,+0,0544]; H2 tidak didukung ρ=0,4685 p=0,124; roster 8 model; LightGBM; baris dibuang 93); `out/run_last.log` diregenerasi dari output notebook (sebelumnya basi 14 Nov, env 4-model); arsip dipisah ke `notebook/archive/` (v1/v2/6model, hasil_untuk_laporan_v2, opt_*, fig_wf_logreg_vs_et, REVIEW_NOTEBOOK_SPRINT) + `archive_scripts/` (skrip v2) | Repo konsisten dengan satu sumber otoritas sebelum Tahap E |
| 2026-12-13 | Angka deck (`src/data/*.ts`) diverifikasi identik dengan v3 (models.ts) — hanya komentar sumber diperbarui ke jalur archive; angka `docs/` pra-2026-12-09 ditetapkan historis, README adalah otoritas | Hindari rewrite deck di luar cakupan |
| 2026-12-13 | **M1 (bug kebocoran adaptasi) diperbaiki & dijalankan.** Aturan keputusan H3 ditulis dulu sebagai sel markdown (sel 78, komit `57786f0` sebelum eksekusi): kronologis > p90 50 undian acak pada ≥2/3 fraksi. Desain baru: holdout seragam 40% terakhir 2023 (258 baris, tak pernah masuk slice), pool 60% awal, `assert` anti-irisan di `fit_eval_adapt`, strategi acak = median 50 undian, kontrol 2022 = 2022 terbaru bertanggal sah, seleksi Bagian 26 hanya 3 kandidat kronologis. Hasil run 2026-12-13 (64 sel, 0 error): **H3 kronologis > acak = False** (1/3 fraksi; hanya 20% lolos p90), kronologis > 2022 = 3/4 fraksi (gagal 5%), recency > full = hanya 1%; seleksi → `chronological_full` 20%, holdout 0,5244, FINAL 0,4718 = +0,0794 vs no-adapt. RQ4/README/registry disinkronkan | Bug M1 memengaruhi verdict; hasil apa pun = temuan sah per aturan pre-registered |
| 2026-12-13 | Pros Limitations dikoreksi 68,5%→67,7% dan 13,0%→12,9% (denominator 93 sama dengan tabel t10); baris registry "33 episode" → 30 (inkonsistensi vs print `n episodes = 30`) | Tutup dua temuan review: prosa ≠ output; registry ≠ print |
| 2026-12-13 | **M1b (tinjauan lanjutan).** (a) Verifikasi kode: `chronological = POOL[:k]` = baris **awal-2023** (terjauh dari holdout), bukan terbaru → narasi diganti "awal-2023" + batasan desain; H3 tidak menguji recency. (b) Eksplorasi berlabel `pool[-k:]` (di luar aturan, komit `0b4e6ec` pre-run): holdout 0,4556/0,5104/0,4975/0,5083 (1/5/10/20%); argmax 20% tetap awal-2023 (0,524 vs 0,508), tapi 5%: terbaru 0,510 > awal 0,427 > median acak 0,474→0,474. (c) Bootstrap FINAL per bulan (sel 116, `t12_delta_final_block_bootstrap`): +0,0794 CI **[0,052; 0,106]** tidak memuat 0. (d) Pros: manfaat "tambah data 2023" dinyatakan mulai ~5% (min 50 undian > no-adapt), +0,0794 disandingkan acak-20% +0,0732 (≈92% tercapai acak), seleksi 20% = argmax seri 0,0003, H3 20% = margin 0,004 bukan dukungan parsial, 2023-vs-2022 per fraksi (3/4). Run 65 sel, 0 error | Menjawab 4 poin tinjauan tanpa mengubah aturan pre-registered |
| 2026-12-13 | **M4+M2 (run 65 sel, 0 error; komit pre-run `9d58960`).** M4: T9 dihitung per model sama (30 seed × LogReg/LightGBM/XGBoost, `t09_acak_vs_temporal_sama_model.csv`): selisih acak−temporal = 0,0627 (LogReg) / 0,1358 (LightGBM) / 0,1082 (XGBoost); baris campur-model 0,1435 dipertahankan di registry dengan label `[CAMPUR MODEL — jangan dikutip]` + 3 baris MODEL SAMA. M2: Bagian 25 dilabeli sensitivitas LogReg_OVR terpisah dari best_model_name; RQ1 diberi paragraf kriteria seleksi eksplisit + disclosure forking paths + "tidak ada model yang terbukti terbaik" dengan CI `t12_bootstrap_berpasangan_prauc`; Conclusion dibuka AUROC/PR-AUC (0,749→0,702→0,622) dan adaptasi disusutkan ke fakta terbukti | Angka registry salah-campur-model tak lagi dikutip; teks model tunggal konsisten |
| 2026-12-13 | **M3 (run 65 sel, 0 error; komit pre-run `bfc839e`).** (a) Sel 68: pernyataan transisi metrik eksplisit — brief lama = Macro F1 (satuan dekomposisi 19.1), naskah = AUROC/PR-AUC makro (seleksi/RQ1/RQ3), F1@0,5 pendamping + asumsi label shift disebut. (b) Wilcoxon turun jadi deskriptif murni: header sel `DESKRIPTIF … BUKAN INFERENSI`, baris registry T6 `… JANGAN DITAFSIRKAN INFERENSIAL` (nilainya 5), md 100 ditegaskan. (c) `fig_final2024_by_model` + garis all-ones baseline (0,468) di samping garis model terbaik. (d) Sel 0: 2 rujukan desain lama "sisa 2023" → holdout seragam 40% terakhir 2023 | Kontradiksi M3 ditutup tanpa menghapus jejak keputusan; B-1 terlihat di figur |
| 2026-12-13 | **M5+M6+M7+M8+M9 (run 66 sel, 0 error; komit pre-run `1224ff7` + 3 fix `6671fb7`/`f7a4f69`/`f0a81d9`).** M5: pagar estimand H1 — tahun uji TETAP 2023, akhir latih ≤2017…≤2022 (6 titik) × LogReg/LightGBM/XGBoost = 18 pelatihan, AUROC makro label eligible (6/6); slope AUROC vs horizon −0,035 / −0,020 / −0,025 per tahun (konfound ukuran latih tersisa, dicatat), tabel `t13_H1_pagar_estimand_fixed2023`; hasil direplikasi di RQ3.4 Discussion. M6: asumsi label shift eksplisit di 19.1 + "16 dari 16 = estimasi titik; CI tidak memuat 0 pada 12/16". M7: bootstrap berpasangan 24.1 → picks dipra-generate & dibagi SEMUA model (CI antar-pembanding sejajar; nilai baru −0,003 [−0,019; +0,014] dsb., disinkron ke RQ1). M8: klaim coding-lag dipersempit ke temuan spesifik 26.2 (kontras antar-periode kompatibel right-censoring). M9: Limitations — seleksi baris "belum diuji, imputasi diparkir"; leakage = nama persis, fuzzy diparkir | 3 crash berturut di sel 78 sempat terjadi: `NameError _P` (baris fit hilang saat relokasi), lalu `KeyError` integer-index pada DataFrame X → `X.iloc`; root cause terakhir = indexing, bukan OOM |
