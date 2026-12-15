# Draft sinkron narasi pasca-run final (2026-12-14)

Terapkan SETELAH run `rerun_final` selesai (log `out/run_kelayakan_final.log` = `ALL CELLS EXECUTED OK`).
Angka di bawah placeholder — ganti dengan output notebook final.

## 1. md 132 (Discussion) — perbaikan rujukan + hasil baru

a) RQ2: kalimat "Sel 26.2 dan 19.5 mengukur penjelasan *coding lag*" → pisahkan rujukan:
   - 26.2 = coding lag (kontras antar-periode, right-censoring kompatibel)
   - 19.5 = ablasi sentinel (bukti proses pengodean: sentinel BERMANFAAT)
   - 19.6 = counterfactual missingness (pola missing 2024 diterapkan ke 2022)
   Kalimat baru: "Lonjakan missingness diukur sebagai bukti proses pengodean: 19.5 membuang
   SEMUA kolom sentinel + date_precision (AUROC makro VAL/TEST/FINAL = X/X/X vs penuh X/X/X,
   delta -X/-X/-X — sentinel membawa sinyal nyata, bukan sekadar artefak), dan 19.6
   menerapkan pola missing 2024 ke VAL(2022) pada model tetap (AUROC X → X, delta -X):
   missingness menjelaskan sebagian kecil penurunan, konsisten dengan 19.2."

b) RQ3.3 (19.2): sinkron CI multi-seed — "delta FINAL 0,0234 CI [lo; hi] (5 seed, random_state
   divariasikan)" + fitur lain dengan CI.

c) RQ3.4 (M5): ganti slope — "Estimand primer M5 (tahun uji tetap 2023, ukuran latih
   DISUBSAMPEL SAMA n=1103): slope AUROC vs horizon LightGBM -0.032 / LogReg -0.018 /
   XGBoost -0.02X per tahun; konfound ukuran latih dihilangkan; H1 rolling-origin diturunkan
   menjadi eksploratif." + catatan varian full (referensi).

d) Paragraf baru setelah RQ4 (atau di RQ3): hasil 19.7 baseline adaptasi murah:
   "Adaptasi murah tanpa fit ulang (model tetap, holdout 2023): retune threshold per label
   → F1 makro FINAL X (vs X tanpa adaptasi, +X); rekalibrasi isotonic → AUROC X, F1 X;
   koreksi label-shift (odds-ratio, proksi 2023) → F1 X (+X). Retune & label-shift bersifat
   rank-invariant → AUROC makro tidak berubah (X): adaptasi murah memindahkan threshold/F1,
   tetapi tidak memperbaiki penurunan peringkat (AUROC)."

## 2. md 133 (Limitations) — update paragraf missingness

- "eksperimen 19.2 menunjukkan efek ini kecil" → tambah: "19.5 mengonfirmasi sentinel
  membawa sinyal (membuang semua sentinel+date_precision menurunkan AUROC X di FINAL);
  19.6 counterfactual: pola missing 2024 di VAL(2022) menurunkan AUROC X — missingness
  menjelaskan sebagian, bukan seluruh, penurunan."
- Update rujukan "eksperimen 19.2 (Sel 'DEKOMPOSISI MISSINGNESS')" + CI multi-seed.

## 3. md 134 (Conclusion) — tambah poin hasil baru

Setelah "**Ketiga,** ... missingness satu fitur tidak menjelaskan seluruh penurunan." tambah:
- "**Kelima (bukti proses pengodean),** sentinel missing membawa sinyal nyata: membuang
  semua kolom sentinel + date_precision menurunkan AUROC makro (X di VAL, X di TEST, X di
  FINAL); counterfactual pola missing 2024 di data 2022 menurunkan AUROC X — perubahan
  proses pelaporan menjelaskan sebagian penurunan, bukan seluruhnya."
- "**Keenam (adaptasi murah),** retune threshold per label pada holdout 2023 menaikkan
  F1 makro FINAL dari X ke X (+X); koreksi label-shift +X; rekalibrasi isotonic mengubah
  AUROC nyaris tidak (X, rank-invariant) — penurunan peringkat tidak dapat diperbaiki
  adaptasi murah, hanya threshold."

## 4. sel 136 (registry) — tambah klaim baru (nama variabel dari sel 79-81/78/104/73)

Tambah di akhir list registry:
```
    # ---- analisis baru reviewer (2026-12-14) ----
    ('19.5', 'AUROC makro model penuh (VAL/TEST/FINAL)', '/'.join(f'{v:.4f}' for v in abl_df['auroc_full'])),
    ('19.5', 'AUROC makro tanpa sentinel+date_precision (VAL/TEST/FINAL)', '/'.join(f'{v:.4f}' for v in abl_df['auroc_no_sentinel'])),
    ('19.5', 'Delta AUROC ablasi sentinel (VAL/TEST/FINAL)', '/'.join(f'{v:+.4f}' for v in abl_df['delta'])),
    ('19.6', 'Counterfactual: VAL asli -> +pola missing 2024 (AUROC makro)', f'{a_orig:.4f} -> {a_mask:.4f}'),
    ('19.6', 'Delta AUROC counterfactual missingness', f'{a_mask - a_orig:+.4f}'),
    ('19.7', 'F1 makro FINAL tanpa adaptasi (threshold 0.5)', round(f_base, 4)),
    ('19.7', 'F1 makro FINAL retune threshold (holdout 2023)', round(f_retune, 4)),
    ('19.7', 'AUROC makro FINAL rekalibrasi isotonic', round(a_iso, 4)),
    ('19.7', 'F1 makro FINAL rekalibrasi isotonic', round(f_iso, 4)),
    ('19.7', 'F1 makro FINAL koreksi label-shift', round(f_ls, 4)),
    ('H1', 'M5 primer: slope AUROC vs horizon (subsampled, LightGBM)', round(m5_slopes[best_model_name], 4)),
    ('H1', 'M5 primer: slope AUROC vs horizon (subsampled, XGBoost)', round(m5_slopes['XGBoost'], 4)),
    ('H1', 'M5 varian full (referensi) slope LightGBM', round(m5_slopes_full.get(best_model_name, float('nan')), 4)),
    ('19.2', 'Delta Macro F1 FINAL drop cyber_conflict_issue (mean 5 seed)', round(float(drop_df.loc[drop_df.feature == 'cyber_conflict_issue', 'delta_FINAL(2024)'].iloc[0]), 4)),
    ('19.2', 'CI 95% delta FINAL cyber_conflict_issue', f"[{drop_df.loc[drop_df.feature == 'cyber_conflict_issue', 'ci95_lo_FINAL(2024)'].iloc[0]:+.4f}, {drop_df.loc[drop_df.feature == 'cyber_conflict_issue', 'ci95_hi_FINAL(2024)'].iloc[0]:+.4f}]"),
    ('24.1', 'CI delta PR-AUC klaster sektor-bulan (LightGBM - XGBoost)', f"[{paired_df2.loc[paired_df2.pembanding == 'XGBoost', 'ci_lo'].iloc[0]:+.4f}, {paired_df2.loc[paired_df2.pembanding == 'XGBoost', 'ci_hi'].iloc[0]:+.4f}]"),
```
Catatan: `m5_slopes_full` = slope varian full (tambahkan di sel 78 tail jika belum ada —
  sel 78 tail menghitung slope hanya untuk subsampled; tambahkan loop full jika diperlukan).

## 5. Verification checklist
- Semua angka di md 132/133/134 cocok output sel final (baca ulang).
- `assert 124+` lulus (log = 0 error).
- docs: REVIEW_KELAYAKAN_RESPONSE.md status → SELESAI; checklist baris log angka final;
  README.md update (H1 primer M5, hasil 19.5-19.7, bootstrap klaster, versi log).
- Freeze: salin final ke nama v4? (keputusan user) — checklist header "v4".
