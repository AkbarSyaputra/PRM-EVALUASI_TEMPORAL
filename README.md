# EVALUASI TEMPORAL ROBUSTNESS DAN STRATEGI ADAPTASI MODEL KLASIFIKASI INSIDEN SIBER GLOBAL DENGAN DATA TERBATAS

Studi berbasis reproduktifitas pada **EuRepoC Global Dataset 1.3** (3.414 insiden siber,
2011–2024). Tugasnya mengklasifikasi `incident_type` secara multi-label (6 label) dari
fitur *early*/*conditionally-available* saja — yaitu informasi yang tersedia pada titik
prediksi insiden, bukan field post-hoc hasil penyelidikan. Pertanyaan utamanya bukan
"seberapa akurat", melainkan **apakah performa yang turun dari waktu ke waktu benar-benar
degradasi model, atau sekadar perubahan bentuk data** (komposisi label dan missingness
yang bergeser menurut periode).

Temuan pokoknya terbalik dari draf sebelumnya: model **memang memburuk** — kualitas
like-for-like rata-rata +0,075 penurunan di FINAL(2024), turun di 15 dari 16 pasangan
model×periode — tetapi **pergeseran komposisi label menutupi sebagian penurunan itu**
(efek komposisi −0,044), sehingga skor mentah hanya turun +0,031. Metrik agregat justru
**menyembunyikan degradasi** (masking effect). Sebagian penurunan juga bersifat mekanis:
fitur yang paling banyak hilang di 2024 dapat dibuang tanpa menjatuhkan skor.
Catatan baseline jujur (temuan B-1): **all-ones** (tebakan konstan semua-positif)
= 0,409 / 0,480 / **0,468** per periode — di FINAL(2024) **semua 8 model berada di
bawahnya**, jadi klaim "model layak untuk triase" harus dibaca relatif terhadap
baseline terkuat, bukan terhadap 0,076 (prevalensi-top1).

## Isi repo

```
├─ notebook/          analisis: dataset, notebook, keluaran
│  ├─ EuRepoC_Temporal_Robustness_Research_8model_v2.ipynb   ← notebook utama
│  ├─ EuRepoC_Temporal_Robustness_Research_8model.ipynb      versi sebelumnya
│  ├─ EuRepoC_Temporal_Robustness_Research_6model.ipynb      versi sebelumnya
│  ├─ archive/        notebook lama (REVISED, SPRINT_OPTIMIZED) + dokumen sprint
│  ├─ dataset/        eurepoc_global_dataset_1_3.csv (satu-satunya input)
│  └─ out/            artifacts: tables/ (30 CSV), figures/, hasil_untuk_laporan.md
├─ docs/              laporan & dokumen pendukung
│  ├─ laporan_kemajuan_revisi3.txt   sumber angka deck
│  ├─ data_presentasi.md             ringkasan per halaman
│  ├─ bagan_alur_metode.md           alur 11 tahap, 2 versi
│  ├─ RESUMEN_8MODEL_V2.md           ringkasan eksekusi notebook v2
│  ├─ REVIEW_NOTEBOOK.md             review kode notebook
│  ├─ RKS_MAPPING.md                 pemetaan RKS → notebook
│  └─ aset/                          bagan1_v6.png, bagan2_v8.png
├─ scripts/           eksekusi & ekstraksi (Python)
│  ├─ exec_v2.py      jalankan notebook v2 penuh
│  ├─ extract_v2.py   tarik angka dari output sel → hasil_untuk_laporan.md
│  ├─ diff_v2.py      bandingkan angka v1 vs v2
│  ├─ fill_docx.py    isi placeholder laporan → revisi4.docx
│  └─ render/         mermaid.min.js + render1/2.html (render bagan)
├─ deck/              slide deck web (React + Vite), 10 halaman — proyek terpisah
│  ├─ src/            App, pages/, components/, data/, styles.css
│  ├─ index.html · vite.config.ts · package.json · tsconfig*.json
│  └─ dist/           hasil build (git-ignored)
└─ README.md
```

## Deck web

`deck/` adalah proyek independen: dependensi, konfigurasi, dan build-nya terpisah
dari analisis di `notebook/`. Tidak ada yang saling mengimpor — deck hanya membaca
angka yang sudah ditulis di `src/data/*.ts`, yang bersumber dari `docs/` dan
`notebook/out/tables/`.

```console
cd deck
npm install
npm run dev      # http://127.0.0.1:5173
npm run build    # keluaran ke deck/dist
```

Navigasi deck: `←`/`→`, `Home`/`End`, tombol nomor di kaki, klik tahap di halaman 3.
Setiap halaman dirancang pas satu layar tanpa gulir pada 1280×720 sampai 1920×1080.

## Menjalankan notebook

```console
pip install -r notebook/requirements.txt
cd notebook
jupyter nbconvert --to notebook --execute --inplace \
    EuRepoC_Temporal_Robustness_Research_8model_v2.ipynb
```

nbconvert mengeksekusi semua sel kode berurutan dalam satu kernel; gagal = sel itu
berhenti dengan traceback di terminal. Bisa juga dibuka manual di Jupyter dan
*Run All* — hasilnya sama karena tidak ada state eksternal.

Berkas data dicari berurutan di `$EUREPOC_WORK_DIR`, `./dataset/`, lalu direktori notebook.
Direktori keluaran juga mengikuti `EUREPOC_WORK_DIR` (default `./out`) — arahkan ke tempat
lain bila ingin artefak tidak menimpa hasil sebelumnya:

```console
EUREPOC_WORK_DIR=/tmp/eurepoc-run jupyter nbconvert --to notebook --execute --inplace \
    notebook/EuRepoC_Temporal_Robustness_Research_8model_v2.ipynb
```

## Desain evaluasi

Split murni kronologis, tidak ada pengacakan. Model dan hyperparameter dipilih **hanya**
pada VAL(2022); FINAL(2024) disentuh sekali, di Bagian 26.

| split | periode | n insiden | peran |
|---|---|---|---|
| TRAIN | ≤ 2021 | 1545 | fitting + vocabulary (`MultiLabelBinarizer`, multi-hot, region tag) |
| VAL | 2022 | 354 | seleksi model dan strategi |
| TEST | 2023 | 723 | walk-forward (≤ 2023), error analysis, stability |
| FINAL | 2024 | 699 | evaluasi sekali, setelah semua keputusan dibekukan |

Preprocessing di-fit di dalam `Pipeline` pada tiap fold training saja. 92 baris tanpa
`start_date` dan baris tanpa target diketahui dibuang; komposisi label baris yang dibuang
dilaporkan terbuka di sel desain split (tidak acak: *Hijacking with Misuse* 68,5% pada
baris yang dibuang vs 52,3% pada baris yang dipakai).

## Status hipotesis

Verdict di bawah dihitung oleh sel notebook dari data, bukan diketik manual, dan
tersimpan sebagai output di dalam notebook itu sendiri.

| hipotesis | verdict | angka kunci |
|---|---|---|
| **H1** (RKS, di-amendmen ke rolling) — performa menurun seiring jarak temporal | ❌ **tidak didukung** | slope +0,0153/tahun < SESOI 0,02; CI 95% (block per tahun uji) [+0,0062; +0,0246]; unit = 33 episode (Wilcoxon n=3 mustahil p<0,05 → amendmen) |
| **F-1** (temuan, bukan hipotesis) — metrik mentah menyembunyikan degradasi | ✅ terbukti | kualitas like-for-like +0,0750 di 15/16 pasangan FINAL(2024); komposisi menutupi −0,0436 → net mentah +0,0314 |
| **B-1** baseline all-ones | ⚠️ model di bawahnya di 2024 | all-ones 0,409/0,480/**0,468**; 8/8 model < 0,468 di FINAL(2024) |
| **H2** — shift distribusi label berasosiasi dengan penurunan | ✅ didukung, lemah | ρ = 0,615; p-perm = 0,038; CI [0,044; 0,871]; efek minimum terdeteksi ≈ 0,732 > ρ |
| **H3** — adaptasi dengan data terbaru lebih baik, urutan kronologis penting | ⚠️ sebagian | kronologis > slice 2022: ya; kronologis > slice acak: **tidak** (di dalam rentang 20 slice acak) |
| **H4** — peringkat importance stabil sepanjang waktu | ❌ tidak lulus ambang 0,70 | ρ: 0,786 (TRAIN↔VAL) → 0,571 (VAL↔TEST) → 0,253 (TRAIN↔TEST) |

## Batasan lingkungan eksekusi

- **8 model**: `xgboost` 3.2.0, `lightgbm` 4.70, `catboost` 1.2.10 terpasang, sehingga
  `MODEL_FACTORY` berisi `LogReg_OVR`, `RandomForest`, `ExtraTrees`, `HistGB`,
  `XGBoost`, `LightGBM`, `CatBoost`, `Chain_LogReg` (`TabPFN` tidak terpasang,
  diecualikan oleh probe di notebook).
- **Importance = permutation importance (Macro F1 drop)**: `shap` tidak terpasang,
  sehingga fallback permutation dipakai untuk seluruh periode.
- Nilai itu di-**assert** di notebook (sel 16 dan sel 22) terhadap konstanta
  `EXPECTED_N_MODELS` (adaptif: `4 + int(HAS_XGB) + int(HAS_LGBM) + int(HAS_CAT)
  + int(HAS_CHAIN) + int(HAS_TABPFN)`) / `EXPECTED_IMPORTANCE_METHOD`, agar narasi
  tidak pernah melaporkan konfigurasi yang berbeda dari yang benar-benar dijalankan.
- Hasil bergantung pada `RANDOM_SEED = 42` (estimator, split, bootstrap, permutation test).

## Hasil modul RADAR (implementasi proposal v2)

Semua modul dieksekusi penuh dalam notebook (0 error). Angka di bawah dari output sel:

| Modul | Hasil utama |
|---|---|
| A — karakterisasi pergeseran | JSD label-combo + CI + ambang permutasi; C2ST (AUC isi/mask/gabungan); missingness drift + CI; audit Zenodo → `EXTERNAL_VALIDATION` (lihat output sel C4) |
| B — atribusi Shapley (**Lampiran eksploratif, di luar cakupan RKS**) | Tier-1: φ_Y=−0,0066, φ_M=−0,0091 (sum=ΔM tepat, err 0); Tier-2: err 3.5e-18; CI bootstrap mencakup nol; **D4 sintetis gagal sebagian → status EKSPLORATIF**; headroom +0,0908 |
| C — adaptasi (evaluasi **remaining-2023**, leak E2 diperbaiki) | Z2 rate terpilih **di VAL saja** = 0,3 (nilai 2024 = pelaporan: 0,4467 vs Z0 0,4227); **H8 terbukti**: L2−L1 = [+0,038; +0,033; +0,027; +0,025] semua > SESOI; **H6 gagal**: margin tidak mengungguli acak |
| D — RADAR-Route (**Lampiran eksploratif**) | routing depth-2 **tidak terbentuk** (dominan tunggal Y) → hasil negatif Tier-3 |
| Statistik | 33 episode rolling (h=1..3); H1 slope +0,0153/tahun, CI **block per tahun uji** [+0,0062; +0,0246] → **False** (slope < SESOI); BSS: **4/6 label kalah dari prediksi konstan** |

Verdict tiap hipotesis (H1–H8) dicetak oleh sel notebook — bukan diketik di README.
