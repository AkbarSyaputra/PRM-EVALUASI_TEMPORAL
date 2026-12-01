// src/data/flow.ts — bagan alur penelitian, dua versi.
// Sumber: docs/bagan_alur_metode.md (verifikasi terhadap eksekusi notebook v2, seed 42).
// Versi awal = 6 model pre-v2; versi terbaru = 8 model + enhancement (⭐).
// status mengikuti kemajuan tahap penelitian pada laporan (Tabel 4.1).

export type FlowStatus = 'done' | 'running' | 'pending';

export interface FlowMethod {
  id: string;
  label: string;
  /** Metode enhancement v2 (hanya ada di versi terbaru). */
  baru: boolean;
}

export interface FlowStage {
  id: string;
  /** T1..T11 */
  kode: string;
  nama: string;
  status: FlowStatus;
  /** Ringkasan tahap untuk panel klik. */
  ringkasan: string;
  metodeLama: FlowMethod[];
  /** Metode baru v2; versi awal tidak memilikinya. */
  metodeBaru: FlowMethod[];
  /** Tahap penelitian laporan yang terkait (keterangan status). */
  tahapLaporan: string;
}

export const flowStages: FlowStage[] = [
  {
    id: 'T1',
    kode: 'T1',
    nama: 'QA Data',
    status: 'done',
    tahapLaporan: 'Tahap 1 — persiapan dan pemeriksaan data (selesai)',
    ringkasan:
      'Audit dataset EuRepoC v1.3: 3.414 × 85 kolom sesuai dokumentasi, tidak ada baris maupun incident_id duplikat, kolom casualties kosong seluruhnya ditemukan, dua pasang kolom berjudul ganda dikeluarkan.',
    metodeLama: [
      { id: 'M1a', label: 'audit 3.414 × 85 · cek duplikat · kolom kosong', baru: false },
    ],
    metodeBaru: [],
  },
  {
    id: 'T2',
    kode: 'T2',
    nama: 'Prapemrosesan',
    status: 'done',
    tahapLaporan: 'Tahap 2 — prapemrosesan data (selesai)',
    ringkasan:
      'Token data hilang dipetakan ke penanda eksplisit MISSING_*, kode negara "NA" (Namibia) dijaga, nilai ganda sel multinilai dihapus dan diurutkan kanonik, empat fitur multinilai dikodekan multi-hot, dan region top-12 diambil dari TRAIN saja.',
    metodeLama: [
      { id: 'M2a', label: 'token missing → sentinel MISSING_*', baru: false },
      { id: 'M2b', label: 'dedup kanonik · multi-hot 4 fitur multinilai', baru: false },
      { id: 'M2c', label: 'region top-12 dari TRAIN · penanda presisi tanggal', baru: false },
    ],
    metodeBaru: [
      { id: 'M2d', label: '⭐ T0_COLS global 54 kolom · assert turunan per kolom mentah', baru: true },
      { id: 'M2e', label: '⭐ date_precision_year_only EXCLUDE + alasan', baru: true },
    ],
  },
  {
    id: 'T3',
    kode: 'T3',
    nama: 'Split Temporal',
    status: 'done',
    tahapLaporan: 'Tahap 3 — pembagian temporal (selesai)',
    ringkasan:
      'Partisi TRAIN (≤2021, 1.545), VALIDATION (2022, 354), TEST (2023, 723), dan FINAL TEST (2024, 699) tanpa tumpang tindih; 93 baris dikeluarkan (92 tanpa tanggal terbaca, 3 tanpa label, 2 memenuhi keduanya).',
    metodeLama: [
      { id: 'M3a', label: 'holdout temporal TRAIN/VAL/TEST/FINAL = 3.321', baru: false },
      { id: 'M3b', label: 'buang baris tanpa tanggal/tanpa label (93)', baru: false },
    ],
    metodeBaru: [
      { id: 'M3c', label: '⭐ konsistensi populasi model · tabel komposisi dibuang + jembatan', baru: true },
    ],
  },
  {
    id: 'T4',
    kode: 'T4',
    nama: 'Baseline',
    status: 'done',
    tahapLaporan: 'Tahap 4 — pembangunan dan perbandingan model (selesai)',
    ringkasan:
      'Tiga baseline: aturan mayoritas (Macro F1 0,000), prevalensi tertinggi (0,076–0,079), dan all-ones (0,409 VAL; 0,480 TEST; 0,468 FINAL eksploratif).',
    metodeLama: [
      { id: 'M4a', label: 'mayoritas · prevalensi-top1 · all-ones · 3 sel terpisah', baru: false },
    ],
    metodeBaru: [
      { id: 'M4b', label: '⭐ 1 tabel gabungan + Δ tiap model − all-ones', baru: true },
    ],
  },
  {
    id: 'T5',
    kode: 'T5',
    nama: 'Pemodelan',
    status: 'done',
    tahapLaporan: 'Tahap 4 — pembangunan dan perbandingan model (selesai)',
    ringkasan:
      'Delapan model pada versi terbaru: Logistic Regression (OvR), Random Forest, Extra Trees, HistGradientBoosting, XGBoost, LightGBM, CatBoost, dan Linear SVM (terkalibrasi). Roster versi awal memuat enam model.',
    metodeLama: [
      { id: 'M5a', label: '6 model: LogReg · RF · ET · HistGB · XGB · LGBM', baru: false },
      { id: 'M5b', label: 'Chain_LogReg opsional · class_weight sebagian model', baru: false },
      { id: 'M5c', label: 'OneHot min_frequency=10 · fit di TRAIN', baru: false },
    ],
    metodeBaru: [
      { id: 'M5d', label: '⭐ +CatBoost + LinearSVM terkalibrasi · Chain → flag HAS_CHAIN_MAIN', baru: true },
      { id: 'M5e', label: '⭐ pembobotan setara sample_weight balanced · tabel sebelum/sesudah', baru: true },
    ],
  },
  {
    id: 'T6',
    kode: 'T6',
    nama: 'Evaluasi',
    status: 'done',
    tahapLaporan: 'Tahap 4 — pembangunan dan perbandingan model (selesai)',
    ringkasan:
      'Metrik utama Macro F1 dengan Micro F1, Weighted F1, Hamming Loss, serta precision/recall makro; ambang per label disetel hanya untuk model terbaik pada VALIDATION saja.',
    metodeLama: [
      { id: 'M6a', label: 'Macro/Micro/Weighted F1 · Hamming · P/R makro', baru: false },
      { id: 'M6b', label: 'ambang per label: hanya model terbaik · VAL saja', baru: false },
    ],
    metodeBaru: [
      { id: 'M6c', label: '⭐ ambang per label semua 8 model · @0.5 vs @tuned', baru: true },
      { id: 'M6d', label: '⭐ CI 95% bootstrap per model × 3 split', baru: true },
      { id: 'M6e', label: '⭐ AUROC + PR-AUC per label & makro', baru: true },
    ],
  },
  {
    id: 'T7',
    kode: 'T7',
    nama: 'Ketahanan',
    status: 'running',
    tahapLaporan: 'Tahap 6 — evaluasi ketahanan temporal (berjalan, 6 dari 16 evaluasi)',
    ringkasan:
      'Walk-forward dan rolling-origin dengan unit inferensi episode; H1 memakai SESOI 0,02 per tahun. Aturan kelayakan utama hanya meloloskan 2 lipatan dari 13, sehingga inferensi bertumpu pada interval kepercayaan block bootstrap.',
    metodeLama: [
      { id: 'M7a', label: 'walk-forward 13 fold · tanpa aturan kelayakan', baru: false },
      { id: 'M7b', label: 'Wilcoxon tunggal LogReg vs ExtraTrees', baru: false },
      { id: 'M7c', label: 'rolling-origin 33 episode (memuat 2024) · H1', baru: false },
    ],
    metodeBaru: [
      { id: 'M7d', label: '⭐ aturan kelayakan latih≥150 · uji≥20 · ≥10 pos/label → 2 fold', baru: true },
      { id: 'M7e', label: '⭐ varian sensitivitas label eligible → 13 fold', baru: true },
      { id: 'M7f', label: '⭐ Wilcoxon best vs 7 + koreksi Holm · 2 varian', baru: true },
      { id: 'M7g', label: '⭐ 30 episode ≤2023 · 2024 → panel eksploratif', baru: true },
    ],
  },
  {
    id: 'T8',
    kode: 'T8',
    nama: 'Pergeseran',
    status: 'done',
    tahapLaporan: 'Tahap 5 — analisis perubahan distribusi (selesai)',
    ringkasan:
      'JSD basis 2, PSI, dan C2ST untuk covariate shift P(X) dan prior shift P(Y) antara TRAIN (≤2021) dengan VALIDATION 2022, TEST 2023, dan FINAL TEST 2024 (eksploratif); pola kekosongan data dideskripsikan per periode.',
    metodeLama: [
      { id: 'M8a', label: 'JSD basis 2 + PSI · 4 pasangan periode', baru: false },
      { id: 'M8b', label: 'C2ST 3 tampilan: isi · mask · gabungan', baru: false },
      { id: 'M8c', label: 'H2: Spearman + permutation 10.000 · 12 pasangan', baru: false },
    ],
    metodeBaru: [
      { id: 'M8d', label: '⭐ pasangan ke-5: TRAIN vs TEST · ringkasan lintas fitur mentah', baru: true },
      { id: 'M8e', label: '⭐ C2ST 4 tampilan: + isi tanpa sentinel MISSING_', baru: true },
      { id: 'M8f', label: '⭐ kurva missingness per tahun 2015–2024', baru: true },
      { id: 'M8g', label: '⭐ H2 pake varian eligible-labels · 12 pasangan', baru: true },
    ],
  },
  {
    id: 'T9',
    kode: 'T9',
    nama: 'Adaptasi',
    status: 'pending',
    tahapLaporan: 'Tahap 7 — pengujian strategi adaptasi (belum dilaksanakan)',
    ringkasan:
      'Pelatihan ulang biasa vs pelatihan ulang berbobot data terbaru (peluruhan kontinu, λ = 0,3) pada irisan kronologis 1, 5, 10, dan 20% dari 644 baris 2023 bertanggal-hari, dengan pembanding irisan acak dan irisan 2022. Hasil adaptasi tidak ditampilkan pada laporan kemajuan ini.',
    metodeLama: [
      { id: 'M9a', label: 'retrain biasa vs bobot tetap 5× kronologis', baru: false },
      { id: 'M9b', label: 'Modul C: Z0–Z3 tanpa label · L1–L3 berlabel', baru: false },
    ],
    metodeBaru: [
      { id: 'M9c', label: '⭐ recency kontinu w=exp(−λ·umur) · λ=0,3 · 5× → sensitivitas', baru: true },
      { id: 'M9d', label: '⭐ block bootstrap pasangan per bulan · blok 1/2/3 · margin 0,01/0,02/0,03 · n=1.000', baru: true },
    ],
  },
  {
    id: 'T10',
    kode: 'T10',
    nama: 'Acak',
    status: 'done',
    tahapLaporan: 'Pembandingan pembagian acak vs temporal (bagian hasil tahap 1–5 pada draf artikel)',
    ringkasan:
      'Split acak 80/20 (30 seed) dibandingkan dengan temporal VAL 2022: Macro F1 0,5818 vs ,5192 (selisih +0,0627). Split acak mencakup semua tahun di fold ujinya sehingga menyalakan kebocoran waktu.',
    metodeLama: [
      { id: 'M10a', label: 'split acak 80/20 · 1 seed', baru: false },
    ],
    metodeBaru: [
      { id: 'M10b', label: '⭐ 30 seed + interval 95% vs temporal VAL + CI · catatan kebocoran waktu', baru: true },
    ],
  },
  {
    id: 'T11',
    kode: 'T11',
    nama: 'Final',
    status: 'pending',
    tahapLaporan: 'Tahap 9 — pengujian akhir dan penyimpulan (menunggu tahap 7 dan 8)',
    ringkasan:
      'Evaluasi FINAL TEST 2024 dan registry klaim. Seluruh bagian yang menyentuh data 2024 berstatus eksploratif; uji akhir konfirmatori hanya bila 2024 belum dipakai untuk keputusan.',
    metodeLama: [
      { id: 'M11a', label: 'FINAL 2024 dievaluasi · claim registry', baru: false },
      { id: 'M11b', label: 'ekspor manual · tanpa tabel CSV terpusat', baru: false },
    ],
    metodeBaru: [
      { id: 'M11c', label: '⭐ daftar akurat bagian menyentuh 2024 · registry 48 klaim', baru: true },
      { id: 'M11d', label: '⭐ save_table → 30 CSV · 19 figur · hasil_untuk_laporan.md', baru: true },
    ],
  },
];
