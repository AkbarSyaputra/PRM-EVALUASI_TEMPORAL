# EVALUASI TEMPORAL ROBUSTNESS DAN STRATEGI ADAPTASI MODEL KLASIFIKASI INSIDEN SIBER GLOBAL DENGAN DATA TERBATAS

Studi berbasis reproduktifitas pada **EuRepoC Global Dataset 1.3** (3.414 insiden
siber, 2011–2024). Tugasnya mengklasifikasi `incident_type` secara multi-label (6
label) dari fitur *early*/*conditionally-available* saja — yaitu informasi yang
tersedia pada titik prediksi insiden, bukan field post-hoc hasil penyelidikan.
Pertanyaan utamanya bukan "seberapa akurat", melainkan **apakah performa yang turun
dari waktu ke waktu benar-benar degradasi model, atau sekadar perubahan bentuk data**
(komposisi label dan missingness yang bergeser menurut periode).

**Sumber otoritas semua angka di README ini: output sel di
`notebook/EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb`**
**(145 sel / 73 sel kode — run 2026-12-14 mengeksekusi 64 sel, 4 sel lain
(129–131, 137) dari run 2026-12-13 (deterministik, seed 42); sel 136 (Claim
Registry) memuat 64 klaim dengan output diverifikasi code==output; sel 140–144
(19.8, respons tinjauan eksternal: CI bootstrap, ablasi initiator_category,
leakage grup fuzzy, bounding baris dibuang, CI slope M5) = kode baru menunggu
eksekusi run berikutnya; 0 error)**.

Temuan pokok:

- **H1 rolling-origin (eksploratif setelah M5) tetap terpenuhi**: slope +0,0328/tahun
  (SESOI 0,02), CI 95% block bootstrap [+0,0125; +0,0544] — performa menurun seiring
  jarak temporal.
- **Metrik mentah menyembunyikan degradasi (temuan F-1)**: kualitas like-for-like
  memburuk di **16/16 pasangan model×periode** (rata-rata +0,0696 di FINAL(2024)),
  tetapi pergeseran komposisi label menutupi −0,0428 → skor mentah tidak monoton
  (6 dari 8 model justru naik dari VAL ke TEST). Efek masking aktif: True.
- **Baseline jujur (B-1)**: all-ones = 0,409 / 0,480 / **0,468** per periode; di
  FINAL(2024) **8 model terbaik pun berada di bawahnya**.
- **H2 (shift ↔ drop) tidak didukung**: Spearman ρ = 0,4685, p-permutasi = 0,124,
  bootstrap CI [−0,269; +0,846] (daya terbatas: efek minimum terdeteksi |ρ| = 0,732).
- **Model utama: LightGBM** — dipilih di VAL(2022) saja dengan PR-AUC makro 0,4746
  (seleksi bebas-threshold; LogReg_OVR unggul hanya di Macro F1@0,5, artefak
  `class_weight`).
- **H1 (estimand primer M5, tahun uji tetap 2023) terpenuhi**: slope AUROC makro
  vs horizon −0,0317 (LightGBM) / −0,0183 (LogReg) / −0,0182 (XGBoost), ukuran latih
  disubsampel sama (konfound ukuran latih dihilangkan); H1 rolling-origin
  (+0,0328/tahun, CI [+0,0125; +0,0544]) diturunkan menjadi eksploratif.
- **Missingness membawa sinyal, bukan sekadar noise (19.5/19.6)**: membuang semua
  sentinel `MISSING_*` + `date_precision` menurunkan AUROC makro −0,022/−0,046/−0,024
  (VAL/TEST/FINAL); counterfactual pola missing 2024 di data 2022 menurunkan AUROC
  0,749 → 0,724 (delta −0,025) — proses pelaporan menjelaskan sebagian, bukan
  seluruh, penurunan.
- **Adaptasi murah (19.7) memindahkan threshold, bukan peringkat**: retune threshold
  holdout menaikkan F1@0,5 FINAL 0,392 → 0,466 (+0,074); rekalibrasi isotonic justru
  menurunkan F1 (0,291); semua varian rank-invariant → AUROC makro tidak berubah (~0,622).
- **Drop satu fitur (19.2)**: membuang `cyber_conflict_issue` memulihkan 50,9% drop
  FINAL LightGBM (delta +0,0234; ketidakpastian sampling → CI bootstrap di sel 19.8);
  fitur lain <25%.

## Isi repo

```
├─ notebook/
│  ├─ EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb  ← NOTEBOOK UTAMA (run final)
│  ├─ EuRepoC_Appendix_Modul_BCD.ipynb         lampiran: Modul B/C/D + H4 (eksekusi penuh)
│  ├─ requirements.txt                         versi terkunci (xgboost 3.2.0, lightgbm 4.7.0)
│  ├─ _rerun_executed.py / _rerun_appendix.py  skrip eksekusi (nbclient, sel demi sel)
│  ├─ dataset/eurepoc_global_dataset_1_3.csv   satu-satunya input
│  ├─ out/                                     hasil run 2026-12-14: tables/ (44 CSV),
│  │                                            figures/, run_last.log
│  └─ archive/                                 SEMUA yang basi: notebook v1/v2/6model,
│                                             log lama, artefak opt_*, hasil_untuk_laporan_v2
├─ docs/                                       dokumen pendukung; angka lama = historis (lihat catatan di bawah)
├─ scripts/                                    eksekusi & ekstraksi aktif (v3)
├─ archive_scripts/                            skrip era v2 (exec/extract/diff/fill_docx) — tidak dipakai
├─ deck/                                       slide deck web (proyek independen)
└─ README.md                                   file ini
```

**Aturan konsistensi:** jika angka di `docs/` (data_presentasi, RESUMEN_8MODEL_V2,
laporan kemajuan, deck) berbeda dengan README/notebook, **menang notebook
`v3_executed`** — dokumen tersebut ditulis sebelum run final 2026-12-14.

## Menjalankan notebook

```console
pip install -r notebook/requirements.txt
cd notebook
jupyter nbconvert --to notebook --execute --inplace \
    EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb
```

nbconvert mengeksekusi semua sel kode berurutan dalam satu kernel; gagal = sel itu
berhenti dengan traceback di terminal. Alternatif yang dipakai untuk run final
(simpan output per sel, tahan terhadap putusnya sesi):

```console
cd notebook
python _rerun_executed.py          # notebook utama
python _rerun_appendix.py          # lampiran Modul B/C/D
```

Berkas data dicari berurutan di `$EUREPOC_WORK_DIR`, `./dataset/`, lalu direktori
notebook. Direktori keluaran juga mengikuti `EUREPOC_WORK_DIR` (default `./out`):

```console
EUREPOC_WORK_DIR=/tmp/eurepoc-run jupyter nbconvert --to notebook --execute --inplace \
    notebook/EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb
```

`out/run_last.log` diregenerasi dari output notebook utama (bukan log eksternal),
sehingga selalu sinkron dengan `.ipynb`.

## Desain evaluasi

Split murni kronologis, tanpa pengacakan. Model dan keputusan dipilih **hanya** pada
VAL(2022); FINAL(2024) disentuh sekali di Bagian 26 dan hasilnya bersifat
eksploratif.

| split | periode | n insiden | peran |
|---|---|---|---|
| TRAIN | ≤ 2021 | 1545 | fitting + vocabulary (`MultiLabelBinarizer` di-fit di TRAIN saja) |
| VAL | 2022 | 354 | seleksi model dan strategi |
| TEST | 2023 | 723 | walk-forward (≤ 2023), error analysis, shift |
| FINAL | 2024 | 699 | evaluasi sekali, setelah keputusan dibekukan |

Preprocessing di-fit di dalam `Pipeline` pada tiap fold training saja. 93 baris
dibuang (92 tanpa `start_date` terbaca, 3 tanpa target) dan komposisi label baris
yang dibuang dilaporkan terbuka: *Hijacking with Misuse* 67,7% pada baris dibuang
vs 52,3% pada baris dipakai (drop tidak acak, jujur soal itu).

## Status hipotesis

Verdict di bawah **dihitung oleh sel notebook** (Claim Registry, Bagian 30) dan
tersimpan sebagai output di dalam notebook itu sendiri.

| hipotesis | verdict | angka kunci (registry) |
|---|---|---|
| **H1** — estimand primer M5 (tahun uji tetap 2023, ukuran latih subsampel sama) | ✅ **terpenuhi** | slope AUROC makro vs horizon −0,0317 (LightGBM) / −0,0183 (LogReg) / −0,0182 (XGBoost); H1 rolling-origin (+0,0328/tahun, CI [+0,0125; +0,0544]) = eksploratif |
| **F-1** (temuan masking, bukan hipotesis) | ✅ terbukti | kualitas like-for-like +0,0696 di 16/16 pasangan FINAL(2024); komposisi −0,0428; mentah monoton turun? **False** |
| **B-1** baseline all-ones | ⚠️ model di bawahnya di 2024 | all-ones 0,409/0,480/**0,4681**; semua model < 0,4681 di FINAL(2024) |
| **H2** — shift distribusi berasosiasi dengan penurunan | ❌ **tidak didukung** | ρ = 0,4685; p-perm = 0,124; CI [−0,269; +0,846]; efek minimum terdeteksi 0,732 |
| **H3** — apakah data terbaru lebih baik | ❌ **tidak terbukti** (pre-registered) | Holdout seragam: "kronologis" di desain = **baris awal-2023** (`POOL[:k]`, terjauh dari holdout — **bukan** uji recency; varian `pool[-k:]` = eksplorasi) > p90 acak 50 undian hanya **1/3 fraksi** (hanya 20%: 0,524 vs 0,520, margin 0,004; 5%: 0,427 **di bawah median** 0,474); vs slice-2022: 3/4 fraksi (kalah di 5%); manfaat menambah data 2023 jelas mulai **~5%** (min 50 undian 0,4245 > 0,4185); FINAL +0,0794 CI [0,052; 0,106] vs acak-20% +0,0732 (≈92% tercapai acak) |
| **H4** — peringkat importance stabil (→ lampiran) | ❌ tidak lulus ambang (ρ ≥ 0,70) | ρ: 0,363 (TRAIN↔VAL), 0,868 (VAL↔TEST), 0,588 (TRAIN↔TEST), 0,390 (TEST↔FINAL) — hanya 1 dari 5 pasangan lulus |

## Roster model & metrik utama

Roster 8 model (di-assert `EXPECTED_N_MODELS`): `LogReg_OVR`, `RandomForest`,
`ExtraTrees`, `HistGB`, `XGBoost`, `LightGBM`, `CatBoost`, `LinearSVM`.

- **Metrik utama: AUROC & PR-AUC makro** (bebas threshold); Macro F1@0,5 sebagai
  pendamping. PR-AUC makro VAL(2022): LightGBM 0,4746, XGBoost 0,4650, LogReg_OVR
  0,4538 — seleksi model memakai VAL saja.
- Macro F1 terbaik VAL(2022) = 0,4383 (LightGBM); baseline prevalensi-top1 0,0763;
  majority 0,0000; all-ones 0,4094.
- Walk-forward aturan utama (≥10 positif/label) hanya **2 lipatan lolos** dari 24
  → inferensi Wilcoxon n=2 mustahil signifikan (p-min 0,5) → dilaporkan
  **deskriptif**; varian sensitivitas (label eligible, ≥5 positif) memberi 13 lipatan
  dan dipakai untuk H2.
- Random split 80/20 (30 seed, LogReg) = 0,5818 [0,5649; 0,5990] — hanya pembanding,
  bukan angka utama.

## Batasan lingkungan eksekusi

- Run final 2026-12-14 (pasca-patch reviewer: M5 estimand, 19.5–19.7, 19.2, registry 64 klaim): Python 3.11.9, pandas 3.1.1, scikit-learn 1.9.1,
  `xgboost` 3.2.0, `lightgbm` 4.7.0, `catboost` 1.2.10; **`shap` tidak terpasang** →
  importance seluruh periode = permutation importance (Macro F1 drop), metode yang
  di-assert `EXPECTED_IMPORTANCE_METHOD`.
- `RANDOM_SEED = 42` di sel konfigurasi (satu-satunya tempat: seed, path via env,
  versi paket, direktori FIG/TABLE).
- Angka deterministik antar-mesin bergantung pada versi di `requirements.txt`.

## Lampiran Modul B/C/D

`notebook/EuRepoC_Appendix_Modul_BCD.ipynb` (10 sel, eksekusi penuh 2026-12-09)
memuat eksplorasi yang dikeluarkan dari naskah utama:

- **Modul B (atribusi Shapley)**: identitas aditif terverifikasi (err = 0);
  CI bootstrap φ mencakup nol → status eksploratif; **headroom +0,1108**;
  audit versi Zenodo: `EXTERNAL_VALIDATION = True`.
- **Modul C (adaptasi)**: probe H8 **tidak didukung** (seluruh k < 0); Z2 rate recency
  dipilih di VAL = 0,0 (recency-weighting tidak mengungguli retrain biasa).
- **Modul D (RADAR-Route)**: D4 sintetis **gagal kriteria** → atribusi retrospektif
  dilaporkan sebagai temuan, bukan klaim valid.
- **H4**: tidak lulus di 4 dari 5 pasangan periode (tabel di Status hipotesis).