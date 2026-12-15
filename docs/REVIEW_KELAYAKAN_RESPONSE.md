# Respons Review #2 - Peta Klaim Reviewer -> Tindakan -> Status

Status: **IMPLEMENTASI SELESAI (patch diterapkan, syntax OK, diff audit bersih vs backup);
angka output final menunggu re-run pasca-patch** (`out/run_kelayakan_reviewer.log`).
Peta tindakan sudah lengkap; hanya nilai numerik Discussion/Conclusion yang akan
disinkron setelah run selesai.
## A. Perbaikan klaim (tanpa analisis baru) - DITERAPKAN

| # | Klaim reviewer | Tindakan | Sel |
|---|---|---|---|
| 3.1 | T0 tidak dilaporkan di RQ1 | RQ1 kini membuka dengan T0→T1 (+0,048 VAL, +0,123 TEST, +0,063 FINAL) + pernyataan kelayakan jujur ("sinyal ranking ada, kelayakan praktis lemah") | md 132 (Discussion RQ1) |
| 3.2 | PR-AUC "bebas prevalensi" salah | md 68: hanya AUROC yang bebas prevalensi; PR-AUC = lift atas prevalensi. Conclusion: PR-AUC disertai catatan ketergantungan prevalensi | md 68, md 133 (Conclusion) |
| 3.3 | SESOI 0,011–0,015 vs output 0,018–0,027 | Komentar SESOI disinkron ke angka output aktual (0,018–0,027, Bagian 19.3) | sel 61 |
| 3.2 | RQ2 sentinel vs label JSD | Klaim dikoreksi: JSD label (incident_type 0,33) terbesar; sentinel = lonjakan proporsi missing (33→83%), JSD per-kolom kecil (0,003); dirujuk ke analisis baru 19.5 | md 132 (Discussion RQ2) |
| 3.5 | "untouched/FINAL/pre-registered" | Istilah diganti pre-specified + disclosure iterasi (2024 terlihat tiap iterasi) di sel 39, 87, 121; sel judul & Limitations sudah memuat disclosure | sel 39, 87, 121 |
| 3.8 | `EXTERNAL_VALIDATION = bool(_n)` bug | Panggilan Zenodo jaringan DIBUANG (offline, deterministik); EXTERNAL_VALIDATION kini = ketersediaan versi dataset eksternal lokal (False: hanya 1.3) | sel 64 (C4) |
| 3.8 | "tidak ada angka diketik manual" terlalu kuat | Klaim dilembutkan: semua angka dapat ditelusuri ke output sel/CSV; angka ringkasan wajib punya sel sumber (Claim Registry) | md 0, md 132, md 135 |
| 3.8 | typo reproduktifitas | → reprodusibilitas | md 0 |

## B. Analisis baru (cakupan minimal reviewer) - DITAMBAHKAN

| # | Klaim reviewer | Analisis baru | Sel |
|---|---|---|---|
| 3.4 | Bukti proses pengodean: buang sentinel | **19.5 Ablasi semua sentinel (MISSING_\*) + date_precision** → AUROC makro VAL/TEST/FINAL vs model penuh | sel 79 |
| 3.4 | Counterfactual missingness | **19.6 Counterfactual**: pola missing 2024 diterapkan ke VAL(2022) → ΔAUROC (model tetap) | sel 80 |
| 3.4 | Perbandingan versi dataset 1.0–1.3 | TIDAK DAPAT dijalankan offline: hanya `eurepoc_global_dataset_1_3.csv` tersedia lokal (1.0–1.2 tidak ada). Dinyatakan sebagai batasan eksplisit di C4 + narasi; panggilan Zenodo dihapus (tidak deterministik) | sel 64 (C4) |
| 3.7 | Baseline adaptasi murah belum ada | **19.7 Baseline adaptasi murah** (model tetap): (i) retune threshold per label di holdout 2023; (ii) rekalibrasi isotonic 2023→2024; (iii) koreksi label-shift odds-ratio (proksi 2023). Evaluasi AUROC+F1 FINAL | sel 81 |
| 3.3 | H1 estimand campur (horizon+tahun uji+ukuran latih) | M5 dijadikan **estimand primer**: tahun uji tetap 2023 + **subsampling ukuran latih sama** (`variant=subsampled`, n_min); rolling-origin diturunkan jadi eksploratif | sel 78, md 77 |
| 3.6 | Bootstrap iid vs klaster | Varian **blok klaster sektor-bulan** (bulan × receiver_category) ditambahkan pada bootstrap berpasangan 24.1 + perbandingan lebar CI; catatan: ID kampanye/aktor tidak tersedia ('name' hampir unik 3404/3414) | sel 104 |
| 3.6 | 19.2 single-seed tanpa CI | Drop-one ablation kini **5 seed** dengan CI antar-seed (delta ± ci95 per split) | sel 73 |

## C. Sudah tertutup sebelum review ini (dari M1b/M2/M3/M5/M9)

- Bagian 25 (LogReg sensitivitas) dilabeli eksploratif; tidak ada model terbukti terbaik (selisih CI memuat 0).
- 93 baris non-acak dibatasi ke 2023 (M9); leakage audit + split murni waktu tetap.
- Wilcoxon diturunkan ke deskriptif (M3); recency/kronologis tidak unggul (M1b).
- Disclosure integritas evaluasi (adaptive data analysis) di sel judul + Limitations.

## D. Batasan yang TIDAK diubah (keputusan desain)

- Tidak ada tuning hyperparameter → dipertahankan sebagai batasan (tidak ada model terbukti terbaik; seleksi bebas-threshold).
- Kalibrasi pada data balanced + VAL only → tetap, batasan.
- Bootstrap klaster kampanye/aktor sejati tidak mungkin: kolom `name` hampir unik, tidak ada ID kampanye.
- Perbandingan versi dataset 1.0–1.2: data tidak tersedia (didisklaim, bukan dianalisis).
