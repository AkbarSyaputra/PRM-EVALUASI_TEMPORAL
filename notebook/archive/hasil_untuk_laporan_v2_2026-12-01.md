# Hasil v2 untuk laporan — semua angka dari eksekusi notebook (bukan ketik manual)

- Notebook: `EuRepoC_Temporal_Robustness_Research_8model_v2.ipynb` — **eksekusi penuh atas-ke-bawah, seed 42**
- Tabel CSV: `notebook/out/tables/*.csv` · Gambar: `notebook/out/figures/`
- Indeks sel = posisi 0-based dalam notebook v2 (121 sel) setelah eksekusi penuh.

## Peta butir -> sel sumber

| butir | sel sumber | tabel CSV |
|---|---|---|
| T1  baseline gabungan (3 baseline) | sel ke-48 | t01_baseline_gabungan_tiga.csv |
| T1  model dikurangi all-ones | sel ke-52 | t01_model_dikurangi_all_ones.csv, t02_B5_T0_vs_T1.csv, t02_T0_daftar_kolom_turunan.csv, t03_performa_roster_8model.csv, t04_ambang_model_terbaik_B4.csv, t04_ambang_per_label_semua_model.csv, t04_pembobotan_sebelum_sesudah.csv |
| T2  T0_COLS global (54 kolom) | sel ke-41 | t10_jembatan_pra_vs_model_2024.csv, t10_komposisi_label_dibuang_vs_dipakai.csv, t10_missingness_ci_per_persen.csv, t10_missingness_populasi_model.csv, t10_prevalensi_label_populasi_model.csv |
| T2  T0 vs T1 per split | sel ke-52 | t01_model_dikurangi_all_ones.csv, t02_B5_T0_vs_T1.csv, t02_T0_daftar_kolom_turunan.csv, t03_performa_roster_8model.csv, t04_ambang_model_terbaik_B4.csv, t04_ambang_per_label_semua_model.csv, t04_pembobotan_sebelum_sesudah.csv |
| T3  roster 8 model | sel ke-52 | t01_model_dikurangi_all_ones.csv, t02_B5_T0_vs_T1.csv, t02_T0_daftar_kolom_turunan.csv, t03_performa_roster_8model.csv, t04_ambang_model_terbaik_B4.csv, t04_ambang_per_label_semua_model.csv, t04_pembobotan_sebelum_sesudah.csv |
| T3  assert jumlah model | sel ke-52 | t01_model_dikurangi_all_ones.csv, t02_B5_T0_vs_T1.csv, t02_T0_daftar_kolom_turunan.csv, t03_performa_roster_8model.csv, t04_ambang_model_terbaik_B4.csv, t04_ambang_per_label_semua_model.csv, t04_pembobotan_sebelum_sesudah.csv |
| T4a pembobotan sebelum-sesudah | sel ke-52 | t01_model_dikurangi_all_ones.csv, t02_B5_T0_vs_T1.csv, t02_T0_daftar_kolom_turunan.csv, t03_performa_roster_8model.csv, t04_ambang_model_terbaik_B4.csv, t04_ambang_per_label_semua_model.csv, t04_pembobotan_sebelum_sesudah.csv |
| T6  walk-forward varian sensitivitas (label eligible) | sel ke-61 | t06_episodes_2024_EKSPLORATIF.csv, t06_episodes_rolling_origin_2024_luar.csv, t06_positif_per_label_per_lipatan.csv, t06_walkforward_kelipatan_lolos_gugur.csv, t06_walkforward_varian_eligible_labels.csv, t07_c2st_4_tampilan.csv, t07_ringkasan_lintas_fitur_jsd_psi.csv, t07_shift_per_kolom_lengkap.csv, t09_acak_30seed_logreg.csv, t09_acak_vs_temporal.csv |
| T6  Wilcoxon aturan utama (>=10 pos/label) | sel ke-99 | t06_wilcoxon_best_vs_7_holm.csv, t06_wilcoxon_best_vs_7_holm_aturan_utama.csv |
| T6  Wilcoxon sensitivitas (label eligible) | sel ke-99 | t06_wilcoxon_best_vs_7_holm.csv, t06_wilcoxon_best_vs_7_holm_aturan_utama.csv |
| T6  H2 memakai varian eligible | sel ke-75 | - |
| T5  AUROC & PR-AUC makro | sel ke-56 | t05_auroc_prauc_per_label_semua_model.csv, t05_ci95_semua_model.csv, t09_acak_30seed_logreg.csv, t09_acak_vs_temporal.csv |
| T6  positif per label per lipatan | sel ke-61 | t06_episodes_2024_EKSPLORATIF.csv, t06_episodes_rolling_origin_2024_luar.csv, t06_positif_per_label_per_lipatan.csv, t06_walkforward_kelipatan_lolos_gugur.csv, t06_walkforward_varian_eligible_labels.csv, t07_c2st_4_tampilan.csv, t07_ringkasan_lintas_fitur_jsd_psi.csv, t07_shift_per_kolom_lengkap.csv, t09_acak_30seed_logreg.csv, t09_acak_vs_temporal.csv |
| T6  Wilcoxon aturan utama (>=10 pos/label) | sel ke-99 | t06_wilcoxon_best_vs_7_holm.csv, t06_wilcoxon_best_vs_7_holm_aturan_utama.csv |
| T6  Wilcoxon sensitivitas (label eligible) | sel ke-99 | t06_wilcoxon_best_vs_7_holm.csv, t06_wilcoxon_best_vs_7_holm_aturan_utama.csv |
| T6  episodes + H1 <=2023 | sel ke-61 | t06_episodes_2024_EKSPLORATIF.csv, t06_episodes_rolling_origin_2024_luar.csv, t06_positif_per_label_per_lipatan.csv, t06_walkforward_kelipatan_lolos_gugur.csv, t06_walkforward_varian_eligible_labels.csv, t07_c2st_4_tampilan.csv, t07_ringkasan_lintas_fitur_jsd_psi.csv, t07_shift_per_kolom_lengkap.csv, t09_acak_30seed_logreg.csv, t09_acak_vs_temporal.csv |
| T7  ringkasan shift lintas fitur | sel ke-64 | t06_episodes_2024_EKSPLORATIF.csv, t06_episodes_rolling_origin_2024_luar.csv, t06_positif_per_label_per_lipatan.csv, t06_walkforward_kelipatan_lolos_gugur.csv, t06_walkforward_varian_eligible_labels.csv, t07_c2st_4_tampilan.csv, t07_kurva_missingness_per_tahun.csv, t07_ringkasan_lintas_fitur_jsd_psi.csv, t07_shift_per_kolom_lengkap.csv |
| T7  C2ST 4 tampilan | sel ke-64 | t06_episodes_2024_EKSPLORATIF.csv, t06_episodes_rolling_origin_2024_luar.csv, t06_positif_per_label_per_lipatan.csv, t06_walkforward_kelipatan_lolos_gugur.csv, t06_walkforward_varian_eligible_labels.csv, t07_c2st_4_tampilan.csv, t07_kurva_missingness_per_tahun.csv, t07_ringkasan_lintas_fitur_jsd_psi.csv, t07_shift_per_kolom_lengkap.csv |
| T7  kurva missingness per tahun | sel ke-66 | t07_c2st_4_tampilan.csv, t07_kurva_missingness_per_tahun.csv, t07_ringkasan_lintas_fitur_jsd_psi.csv, t07_shift_per_kolom_lengkap.csv |
| T8  delta adaptasi block bootstrap | sel ke-83 | t08_delta_adaptasi_block_bootstrap.csv |
| T9  acak 30 seed vs temporal | sel ke-58 | t05_auroc_prauc_per_label_semua_model.csv, t05_ci95_semua_model.csv, t06_episodes_2024_EKSPLORATIF.csv, t06_episodes_rolling_origin_2024_luar.csv, t06_positif_per_label_per_lipatan.csv, t06_walkforward_kelipatan_lolos_gugur.csv, t06_walkforward_varian_eligible_labels.csv, t09_acak_30seed_logreg.csv, t09_acak_vs_temporal.csv |
| T10 prevalensi populasi model | sel ke-43 | t10_jembatan_pra_vs_model_2024.csv, t10_missingness_ci_per_persen.csv, t10_missingness_populasi_model.csv, t10_prevalensi_label_populasi_model.csv |
| T10 missingness populasi model | sel ke-43 | t10_jembatan_pra_vs_model_2024.csv, t10_missingness_ci_per_persen.csv, t10_missingness_populasi_model.csv, t10_prevalensi_label_populasi_model.csv |
| T10 jembatan pra vs model 2024 | sel ke-43 | t10_jembatan_pra_vs_model_2024.csv, t10_missingness_ci_per_persen.csv, t10_missingness_populasi_model.csv, t10_prevalensi_label_populasi_model.csv |
| T11 fakta diskusi (roster) | sel ke-112 | t11_fakta_diskusi_roster.csv |
| T12 claim registry | sel ke-117 | - |
| H2 asosiasi shift vs drop | sel ke-75 | - |

---

## Nilai siap salin per butir

### T1  baseline gabungan (3 baseline) — sel ke-48
```
=== v2 Task 1: TIGA BASELINE DALAM SATU TABEL (VAL/TEST/FINAL) ===
       baseline       split  macro_f1  micro_f1  weighted_f1  hamming  precision_macro  recall_macro
  majority_rule   VAL(2022)    0.0000    0.0000       0.0000   0.2707           0.0000        0.0000
  majority_rule  TEST(2023)    0.0000    0.0000       0.0000   0.3488           0.0000        0.0000
  majority_rule FINAL(2024)    0.0000    0.0000       0.0000   0.3410           0.0000        0.0000
prevalence_top1   VAL(2022)    0.0763    0.2260       0.0835   0.3385           0.0494        0.1667
prevalence_top1  TEST(2023)    0.0786    0.1995       0.0695   0.4126           0.0514        0.1667
prevalence_top1 FINAL(2024)    0.0784    0.2020       0.0707   0.4051           0.0513        0.1667
       all_ones   VAL(2022)    0.4094    0.4261       0.4877   0.7293           0.2707        1.0000
       all_ones  TEST(2023)    0.4802    0.5172       0.6231   0.6512           0.3488        1.0000
       all_ones FINAL(2024)    0.4681    0.5085       0.6271   0.6590           0.3410        1.0000

all-ones Macro F1 per split (referensi delta model):
split
VAL(2022)      0.4094
TEST(2023)     0.4802
FINAL(2024)    0.4681
```

### T1  model dikurangi all-ones — sel ke-52
```
=== v2 Task 1: MACRO F1 MODEL DIKURANGI MACRO F1 ALL-ONES ===
split         VAL(2022) minus all_ones  TEST(2023) minus all_ones  FINAL(2024) minus all_ones
model                                                                                        
CatBoost                       -0.0180                    -0.0555                     -0.0431
ExtraTrees                     -0.0711                    -0.1172                     -0.1260
HistGB                         -0.0190                    -0.0581                     -0.1070
LightGBM                        0.0289                    -0.0112                     -0.0757
LinearSVM                      -0.1385                    -0.2065                     -0.2247
LogReg_OVR                      0.1097                     0.0141                     -0.0454
RandomForest                    0.0053                    -0.0480                     -0.0710
XGBoost                         0.0281                    -0.0226                     -0.0659
Semua angka > 0 berarti model mengalahkan tebakan semua-positif pada periode itu.
OK: 8 model aktif sesuai narasi 8-model.
```

### T2  T0_COLS global (54 kolom) — sel ke-41
```
=== v2 Task 2: T0_COLS (global) = 54 kolom ===
Per kolom mentah awal: {'receiver_regions': 13, 'receiver_category': 13, 'receiver_subcategory': 27, 'source_disclosure': 1}
date_precision_year_only masuk T0? False | alasan: bukan turunan dari 4 kolom mentah awal (presisi = atribut pelaporan).
Isi T0_COLS: ['region_ASIA', 'region_NATO', 'region_EUROPE', 'region_NORTHAM', 'region_MEA', 'region_SCO', 'region_EU', 'region_MENA', 'region_SCS', 'region_NEA', 'region_SASIA', 'region_EASTEU', 'region_untagged', 'receiver_category__Corporate Targets (corporate targets only coded if the respective company is not part of the critical infrastructure definition)', 'receiver_category__Critical infrastructure', 'receiver_category__Education', 'receiver_category__End user(s) / specially protected groups', 'receiver_category__International / supranational organization', 'receiver_category__MISSING_UNKNOWN', 'receiver_category__Media', 'receiver_category__Other', 'receiver_category__Science', 'receiver_category__Social groups', 'receiver_category__State institutions / political system', 'receiver_category__INFREQUENT', 'receiver_category_partial_missing', 'receiver_subcategory__Advocacy / activists (e.g. human rights organizations)', 'receiver_subcategory__Chemicals', 'receiver_subcategory__Civil service / administration', 'receiver_subcategory__Defence industry', 'receiver_subcategory__Election infrastructure / related systems', 'receiver_subcategory__Energy', 'receiver_subcategory__Ethnic', 'receiver_subcategory__Finance', 'receiver_subcategory__Government / ministries', 'receiver_subcategory__Health', 'receiver_subcategory__Intelligence agencies', 'receiver_subcategory__Judiciary', 'receiver_subcategory__Legislative', 'receiver_subcategory__MISSING_NOT_REPORTED', 'receiver_subcategory__Military', 'receiver_subcategory__Other (e.g., embassies)', 'receiver_subcategory__Other social groups', 'receiver_subcategory__Police', 'receiver_subcategory__Political opposition / dissidents / expats', 'receiver_subcategory__Political parties', 'receiver_subcategory__Religious', 'receiver_subcategory__Research', 'receiver_subcategory__Telecommunications', 'receiver_subcategory__Terrorist', 'receiver_subcategory__Transportation', 'receiver_subcategory__INFREQUENT', 'receiver_subcategory_partial_missing', 'source_disclosure_p']
```

### T2  T0 vs T1 per split — sel ke-52
```
=== v2 B5: SKENARIO T0 vs T1 (T0_COLS GLOBAL) ===
T0 (early-only): 54 fitur | T1 (early+delayed): 84 fitur
kolom_mentah_asal
receiver_category       [receiver_category__Corporate Targets (corpora...
receiver_regions        [region_ASIA, region_NATO, region_EUROPE, regi...
receiver_subcategory    [receiver_subcategory__Advocacy / activists (e...
source_disclosure                                   [source_disclosure_p]

[table] t02_B5_T0_vs_T1 -> C:\Users\akbar\orca\projects\PRM-EVALUASI_TEMPORAL\notebook\out\tables\t02_B5_T0_vs_T1.csv
split               FINAL(2024)  TEST(2023)  VAL(2022)
scenario                                              
T0 (awal-saja)           0.4053      0.4320     0.4845
T1 (awal+tertunda)       0.4227      0.4943     0.5192
Catatan: T0 = angka utama klaim klasifikasi dini; T1 = batas atas.
```

### T3  roster 8 model — sel ke-52
```
Roster utama: ['LogReg_OVR', 'RandomForest', 'ExtraTrees', 'HistGB', 'XGBoost', 'LightGBM', 'CatBoost', 'LinearSVM']

       model       split  macro_f1  micro_f1  weighted_f1  hamming  precision_macro  recall_macro
  LogReg_OVR   VAL(2022)    0.5192    0.5525       0.5652   0.3150           0.4222        0.7174
  LogReg_OVR  TEST(2023)    0.4943    0.5652       0.6097   0.3781           0.4252        0.6741
  LogReg_OVR FINAL(2024)    0.4227    0.5080       0.5498   0.4037           0.3729        0.5524
RandomForest   VAL(2022)    0.4147    0.5340       0.5045   0.2613           0.4756        0.4341
RandomForest  TEST(2023)    0.4322    0.5929       0.5838   0.2842           0.4430        0.4303
RandomForest FINAL(2024)    0.3971    0.5481       0.5431   0.3102           0.4132        0.3976
  ExtraTrees   VAL(2022)    0.3383    0.4958       0.4472   0.2547           0.4623        0.3367
  ExtraTrees  TEST(2023)    0.3630    0.5775       0.5374   0.2628           0.4630        0.3317
  ExtraTrees FINAL(2024)    0.3421    0.5311       0.5001   0.2876           0.4414        0.3137
      HistGB   VAL(2022)    0.3904    0.5068       0.4764   0.2566           0.4592        0.3801
      HistGB  TEST(2023)    0.4221    0.5967       0.5696   0.2630           0.4960        0.3935
      HistGB FINAL(2024)    0.3612    0.5301       0.5120   0.2942           0.4138        0.3322
     XGBoost   VAL(2022)    0.4375    0.5241       0.5067   0.2599           0.4580        0.4378
     XGBoost  TEST(2023)    0.4576    0.6007       0.5844   0.2669           0.5018        0.4326
     XGBoost FINAL(2024)    0.4022    0.5483       0.5374   0.2899           0.4460        0.3747
    LightGBM   VAL(2022)    0.4383    0.5261       0.5106   0.2688           0.4471        0.4526
    LightGBM  TEST(2023)    0.4690    0.6003       0.5902   0.2695           0.5069        0.4452
    LightGBM FINAL(2024)    0.3924    0.5394       0.5308   0.3009           0.4242        0.3739
    CatBoost   VAL(2022)    0.3914    0.5036       0.4721   0.2618           0.4777        0.3860
    CatBoost  TEST(2023)    0.4247    0.5877       0.5610   0.2759           0.4516        0.4151
    CatBoost FINAL(2024)    0.4250    0.5545       0.5432   0.2961           0.4384        0.4274
   LinearSVM   VAL(2022)    0.2709    0.4637       0.3950   0.2571           0.2622        0.2812
   LinearSVM  TEST(2023)    0.2737    0.4722       0.4262   0.2999           0.3230        0.2544
   LinearSVM FINAL(2024)    0.2434    0.4416       0.3985   0.3159           0.2670        0.2326
[table] t03_performa_roster_8model -> C:\Users\akbar\orca\projects\PRM-EVALUASI_TEMPORAL\notebook\out\tables\t03_performa_roster_8model.csv

[table] t04_pembobotan_sebelum_sesudah -> C:\Users\akbar\orca\projects\PRM-EVALUASI_TEMPORAL\notebook\out\tables\t04_pembobotan_sebelum_sesudah.csv
```

### T3  assert jumlah model — sel ke-52
```
OK: 8 model aktif sesuai narasi 8-model.
```

### T4a pembobotan sebelum-sesudah — sel ke-52
```
PEMBOTAN SEBELUM vs SESUDAH (HistGB/XGBoost/CatBoost) ===
   model       split  macro_f1_sebelum  macro_f1_sesudah   delta
  HistGB   VAL(2022)            0.3879            0.3904  0.0025
  HistGB  TEST(2023)            0.4171            0.4221  0.0050
  HistGB FINAL(2024)            0.3750            0.3612 -0.0138
 XGBoost   VAL(2022)            0.4364            0.4375  0.0011
 XGBoost  TEST(2023)            0.4469            0.4576  0.0106
 XGBoost FINAL(2024)            0.3877            0.4022  0.0145
CatBoost   VAL(2022)            0.3698            0.3914  0.0216
CatBoost  TEST(2023)            0.4205            0.4247  0.0042
CatBoost FINAL(2024)            0.3863            0.4250  0.0387
Catatan: LogReg/RF/ExtraTrees/LightGBM/LinearSVM sudah balanced sejak awal (class_weight) -> tidak masuk tabel ini; perlakuan kini setara di 8 model.

Best model by VAL(2022) Macro F1 (selected using VALIDATION only, never 2024): LogReg_OVR
[table] t01_model_dikurangi_all_ones -> C:\Users\akbar\orca\projects\PRM-EVALUASI_TEMPORAL\notebook\out\tables\t01_model_dikurangi_all_ones.csv
```

### T6  walk-forward varian sensitivitas (label eligible) — sel ke-61
```
VARIAN SENSITIVITAS: Macro F1 atas label eligible (>= 10 positif) ===
Fold terhitung: 13 (varian utama: 2)
 test_year  n_train  n_test  min_pos_label  macro_f1
      2011      158     140             10    0.5862
      2012      298     119             10    0.5835
      2013      417     147             10    0.7068
      2014      564     107             10    0.6433
      2015      671     131             10    0.7014
      2016      802     166             10    0.7292
      2017      968     135             10    0.6750
      2018     1103     120             10    0.8188
      2019     1223      91             10    0.5646
      2020     1314      71             10    0.5994
      2021     1385     160             10    0.5526
      2022     1545     354             10    0.5192
      2023     1899     723             10    0.5338
Catatan: label dengan <10 positif di fold itu dikecualikan dari makro pada varian ini; angka utama (fold gugur bila ada label <10) tetap di tabel sebelumnya.
```

### T6  Wilcoxon aturan utama (>=10 pos/label) — sel ke-99
```
WILCOXON [aturan utama (>=10 pos/label)]: LogReg_OVR vs 7 MODEL LAIN | n lipatan=2 ===
                       varian model_terbaik model_pembanding  n_lipatan  selisih_rata2  p_mentah  rank_biserial_r  p_holm  signifikan_holm_005
aturan utama (>=10 pos/label)    LogReg_OVR     RandomForest          2         0.0549       0.5              1.0     1.0                False
aturan utama (>=10 pos/label)    LogReg_OVR       ExtraTrees          2         0.1378       0.5              1.0     1.0                False
aturan utama (>=10 pos/label)    LogReg_OVR           HistGB          2         0.0901       0.5              1.0     1.0                False
aturan utama (>=10 pos/label)    LogReg_OVR          XGBoost          2         0.0578       0.5              1.0     1.0                False
aturan utama (>=10 pos/label)    LogReg_OVR         LightGBM          2         0.0463       0.5              1.0     1.0                False
aturan utama (>=10 pos/label)    LogReg_OVR         CatBoost          2         0.1163       0.5              1.0     1.0                False
aturan utama (>=10 pos/label)    LogReg_OVR        LinearSVM          2         0.2474       0.5              1.0     1.0                False
p minimum yang mungkin (2/2^n) dengan n=2: 0.500000
```

### T6  Wilcoxon sensitivitas (label eligible) — sel ke-99
```
WILCOXON [sensitivitas (label eligible)]: LogReg_OVR vs 7 MODEL LAIN | n lipatan=13 ===
                       varian model_terbaik model_pembanding  n_lipatan  selisih_rata2  p_mentah  rank_biserial_r  p_holm  signifikan_holm_005
sensitivitas (label eligible)    LogReg_OVR        LinearSVM         13         0.1981    0.0002           1.0000  0.0017                 True
sensitivitas (label eligible)    LogReg_OVR           HistGB         13         0.1013    0.0005           0.9780  0.0029                 True
sensitivitas (label eligible)    LogReg_OVR         LightGBM         13         0.0706    0.0007           0.9560  0.0037                 True
sensitivitas (label eligible)    LogReg_OVR       ExtraTrees         13         0.1161    0.0007           0.9560  0.0037                 True
sensitivitas (label eligible)    LogReg_OVR         CatBoost         13         0.1010    0.0007           0.9560  0.0037                 True
sensitivitas (label eligible)    LogReg_OVR          XGBoost         13         0.0887    0.0012           0.9341  0.0037                 True
sensitivitas (label eligible)    LogReg_OVR     RandomForest         13         0.0469    0.0105           0.7802  0.0105                 True
p minimum yang mungkin (2/2^n) dengan n=13: 0.000244
[table] t06_wilcoxon_best_vs_7_holm_aturan_utama -> C:\Users\akbar\orca\projects\PRM-EVALUASI_TEMPORAL\notebook\out\tables\t06_wilcoxon_best_vs_7_holm_aturan_utama.csv
[table] t06_wilcoxon_best_vs_7_holm -> C:\Users\akbar\orca\projects\PRM-EVALUASI_TEMPORAL\notebook\out\tables\t06_wilcoxon_best_vs_7_holm.csv

CATATAN: p-value DESKRIPTIF -- lipatan walk-forward berbagi data latih kumulatif (train <= tahun T), sehingga lipatan tidak independen.
PERINGATAN RESOLUSI: varian n=13/2 memberi p-min besar; klaim signifikansi hanya sah dari varian ber-n memadai.
```

### T6  H2 memakai varian eligible — sel ke-75
```
H2 memakai varian eligible-labels: 13 fold (varian utama hanya 2 fold)
Fold walk-forward yang dipakai: [2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023]
Pasangan fold: 12  (tahun 2011..2023)
```

### T5  AUROC & PR-AUC makro — sel ke-56
```
AUROC & PR-AUC MAKRO PER MODEL ===
             auroc_macro                      pr_auc_macro                     
split        FINAL(2024) TEST(2023) VAL(2022)  FINAL(2024) TEST(2023) VAL(2022)
model                                                                          
CatBoost          0.6348     0.6939    0.7360       0.4269     0.4738    0.4527
ExtraTrees        0.6248     0.6817    0.7279       0.4135     0.4467    0.4317
HistGB            0.6289     0.6931    0.7411       0.4272     0.4850    0.4730
LightGBM          0.6218     0.7023    0.7490       0.4206     0.4917    0.4746
LinearSVM         0.5848     0.6581    0.7331       0.3862     0.4625    0.4548
LogReg_OVR        0.5832     0.6620    0.7400       0.3872     0.4633    0.4538
RandomForest      0.6287     0.6890    0.7458       0.4173     0.4554    0.4525
XGBoost           0.6423     0.7087    0.7403       0.4344     0.4943    0.4650
Catatan: label dengan satu kelas di split (auroc NaN) dikecualikan dari rata-rata makro; FINAL(2024) = EKSPLORATIF.
```

### T6  positif per label per lipatan — sel ke-61
```
JUMLAH POSITIF PER LABEL PER LIPATAN (ditandai lulus/tidak) ===
test_year                 2000  2001  2002  2003  2004  2005  2006  2007  2008  2009  2010  2011  2012  2013  2014  2015  2016  2017  2018  2019  2020  2021  2022  2023
label                                                                                                                                                                   
Data theft                   0     1     1     1     2     2    12    19    17    22    23    37    36    32    38    59    56    76    76    58    42    64   105   223
Data theft & Doxing          0     0     0     0     0     0     0     0     2     1     2    24    19    32    14    16    41    10     7     4     4    21    58    88
Disruption                   3     5     0     0     2     2     2    11    10     8    10    84    64    92    60    54    75    35    28    20     9    32   133   384
Hijacking with Misuse        0     1     0     0     1     1     1     3     1     4     5    12    21    19    29    43    50    72    68    60    49    83   172   522
Hijacking without Misuse     0     0     0     1     0     0     2     0     0     2     1     2     6     3     3     4     2     9     3    11    16    47    73    82
Ransomware                   0     0     0     0     0     0     0     0     0     0     0     0     0     0     0     0     0     6     2     3     4     9    34   214
```

### T6  episodes + H1 <=2023 — sel ke-61
```
=== H1 ROLLING-ORIGIN (inferensi episode, test_year <= 2023) ===
referensi VAL(2022) Macro F1 (LogReg_OVR) = 0.5192
kemiringan decline vs horizon = +0.0123 per tahun (SESOI = 0.02)
CI 95% block bootstrap per tahun uji = [+0.0044, +0.0205]
H1 didukung (CI-bawah > 0 DAN slope >= SESOI)? False
```

### T7  ringkasan shift lintas fitur — sel ke-64
```
RINGKASAN SHIFT LINTAS FITUR MENTAH (per pasangan periode) ===
                        pair        metric  rata2  median  maksimum                                                                                                                                fitur_teratas
   TEST(2023) vs FINAL(2024) JS_divergence 0.0057  0.0009    0.0890                   zero_days_p=0.0484; incident_type=0.0299; source_disclosure=0.0228; mitre_initial_access=0.0168; initiator_category=0.0139
   TEST(2023) vs FINAL(2024)           PSI 0.0346  0.0051    0.6133                 zero_days_p=0.3301; incident_type=0.1762; source_disclosure=0.1301; mitre_initial_access=0.1006; cyber_conflict_issue=0.0811
TRAIN(<=2021) vs FINAL(2024) JS_divergence 0.0392  0.0105    0.4769      incident_type=0.3351; initiator_category=0.2277; source_disclosure=0.1754; offline_conflict_level=0.1087; offline_conflict_issue=0.0601
TRAIN(<=2021) vs FINAL(2024)           PSI 0.2621  0.0752    3.4957      incident_type=2.4724; initiator_category=1.4026; source_disclosure=1.0601; offline_conflict_level=0.7443; offline_conflict_issue=0.4142
 TRAIN(<=2021) vs TEST(2023) JS_divergence 0.0333  0.0101    0.3918      incident_type=0.3321; initiator_category=0.1601; offline_conflict_level=0.1304; source_disclosure=0.0918; offline_conflict_issue=0.0513
 TRAIN(<=2021) vs TEST(2023)           PSI 0.2246  0.0583    2.9298      incident_type=2.9298; initiator_category=0.9640; offline_conflict_level=0.9487; source_disclosure=0.5311; offline_conflict_issue=0.3461
  TRAIN(<=2021) vs VAL(2022) JS_divergence 0.0236  0.0055    0.1422 incident_type=0.1422; offline_conflict_level=0.1362; mitre_initial_access=0.1227; offline_conflict_issue=0.0465; cyber_conflict_issue=0.0274
  TRAIN(<=2021) vs VAL(2022)           PSI 0.1445  0.0375    0.8919 incident_type=0.8919; offline_conflict_level=0.8624; mitre_initial_access=0.8170; offline_conflict_issue=0.2800; cyber_conflict_issue=0.1698
     VAL(2022) vs TEST(2023) JS_divergence 0.0191  0.0046    0.1381      incident_type=0.1381; offline_conflict_level=0.0929; initiator_category=0.0713; source_disclosure=0.0654; offline_conflict_issue=0.0320
     VAL(2022) vs TEST(2023)           PSI 0.1157  0.0263    1.2066      incident_type=1.2066; offline_conflict_level=0.5580; initiator_category=0.4084; source_disclosure=0.3745; offline_conflict_issue=0.1832
```

### T7  C2ST 4 tampilan — sel ke-64
```
CLASSIFIER TWO-SAMPLE TEST (AUC ~0.5 = tak terdeteksi) ===
                        pair                        view    AUC  AUC_sd  shift_detected
  TRAIN(<=2021) vs VAL(2022)                isi (values) 0.8978  0.0866            True
  TRAIN(<=2021) vs VAL(2022) isi tanpa sentinel MISSING_ 0.8827  0.0774            True
  TRAIN(<=2021) vs VAL(2022)        mask (observability) 0.6579  0.0689            True
  TRAIN(<=2021) vs VAL(2022)         gabungan (isi+mask) 0.8980  0.0869            True
     VAL(2022) vs TEST(2023)                isi (values) 0.7592  0.0761            True
     VAL(2022) vs TEST(2023) isi tanpa sentinel MISSING_ 0.7521  0.0687            True
     VAL(2022) vs TEST(2023)        mask (observability) 0.6831  0.0715            True
     VAL(2022) vs TEST(2023)         gabungan (isi+mask) 0.7593  0.0758            True
   TEST(2023) vs FINAL(2024)                isi (values) 0.6591  0.1041           False
   TEST(2023) vs FINAL(2024) isi tanpa sentinel MISSING_ 0.6712  0.1013           False
   TEST(2023) vs FINAL(2024)        mask (observability) 0.5944  0.1114           False
   TEST(2023) vs FINAL(2024)         gabungan (isi+mask) 0.6594  0.1048           False
 TRAIN(<=2021) vs TEST(2023)                isi (values) 0.9517  0.0489            True
 TRAIN(<=2021) vs TEST(2023) isi tanpa sentinel MISSING_ 0.9274  0.0560            True
 TRAIN(<=2021) vs TEST(2023)        mask (observability) 0.7337  0.0634            True
 TRAIN(<=2021) vs TEST(2023)         gabungan (isi+mask) 0.9507  0.0495            True
TRAIN(<=2021) vs FINAL(2024)                isi (values) 0.9498  0.0515            True
TRAIN(<=2021) vs FINAL(2024) isi tanpa sentinel MISSING_ 0.9308  0.0245            True
TRAIN(<=2021) vs FINAL(2024)        mask (observability) 0.6652  0.0877           False
TRAIN(<=2021) vs FINAL(2024)         gabungan (isi+mask) 0.9493  0.0525            True
[table] t07_c2st_4_tampilan -> C:\Users\akbar\orca\projects\PRM-EVALUASI_TEMPORAL\notebook\out\tables\t07_c2st_4_tampilan.csv
```

### T7  kurva missingness per tahun — sel ke-66
```
MISSINGNESS PER TAHUN (%), POPULASI MODEL ===
 year   n  cyber_conflict_issue  offline_conflict_issue  initiator_category  mitre_initial_access  zero_days
 2015 131                  29.8                    60.3                15.3                  97.7        0.0
 2016 166                  22.9                    73.5                13.3                  99.4        0.0
 2017 135                  45.2                    72.6                23.0                  95.6        3.0
 2018 120                  40.0                    72.5                20.8                  95.8        0.8
 2019  91                  33.0                    59.3                18.7                  91.2        6.6
 2020  71                  35.2                    62.0                22.5                  77.5        1.4
 2021 160                  36.9                    65.0                30.6                  73.1        0.0
 2022 354                  40.1                    49.4                27.7                  63.0        3.1
 2023 723                  72.6                    79.3                47.0                  78.6        1.8
 2024 699                  82.5                    85.8                58.9                  86.1       14.0
Pola non-monoton (contoh): mitre_initial_access turun tajam lalu naik lagi; zero_days loncat di 2024 -- bukan tren linear, sehingga imputasi/tren-tren monotonik tidak cocok untuk fitur ini.
```

### T8  delta adaptasi block bootstrap — sel ke-83
```
DELTA = RECENCY - RETRAIN, BLOCK BOOTSTRAP PER BULAN (sisa 2023) ===
 fraction   k  block_size_bulan  n_blok  n_remaining  delta   ci_lo  ci_hi  n_boot  ci_lo_margin_0.01  ci_lo_margin_0.02  ci_lo_margin_0.03
     0.01   6                 1      12          638 0.0016 -0.0154 0.0161    1000              False              False              False
     0.01   6                 2       6          638 0.0016 -0.0089 0.0097    1000              False              False              False
     0.01   6                 3       4          638 0.0016 -0.0171 0.0176    1000              False              False              False
     0.05  32                 1      11          612 0.0264  0.0093 0.0399    1000              False              False              False
     0.05  32                 2       6          612 0.0264  0.0066 0.0418    1000              False              False              False
     0.05  32                 3       4          612 0.0264 -0.0000 0.0404    1000              False              False              False
     0.10  64                 1      11          580 0.0239 -0.0039 0.0449    1000              False              False              False
     0.10  64                 2       6          580 0.0239  0.0050 0.0457    1000              False              False              False
     0.10  64                 3       4          580 0.0239  0.0100 0.0390    1000               True              False              False
     0.20 129                 1      10          515 0.0277  0.0091 0.0461    1000              False              False              False
     0.20 129                 2       5          515 0.0277  0.0135 0.0436    1000               True              False              False
     0.20 129                 3       4          515 0.0277  0.0181 0.0430    1000               True              False              False
Interpretasi: CI 95% (persentil 2,5/97,5) per ukuran blok; kolom `ci_lo_margin_*` = CI-bawah melewati margin praktis (0,01/0,02/0,03). Bila CI memuat 0 di SEMUA ukuran blok, efek recency tidak dapat dibedakan dari retrain biasa -- itu hasil sah untuk dilaporkan.
```

### T9  acak 30 seed vs temporal — sel ke-58
```
30 SEED ACAK 80/20 vs TEMPORAL VAL ===
                        metode   n  macro_f1_rata2  ci_lo  ci_hi
  acak 80/20 (30 seed, LogReg)  30          0.5818 0.5649 0.5990
temporal VAL(2022), LogReg_OVR 354          0.5192 0.4895 0.5461
Selisih (acak - temporal) = +0.0627
CATATAN KRITIS: split acak mencakup SEMUA tahun (termasuk 2023 & 2024) di fold ujinya -> kebocoran waktu; skor acak bukan estimasi generalisasi temporal, hanya penanda besarnya keuntungan yang diberi pembagian acak.
```

### T10 prevalensi populasi model — sel ke-43
```
PREVALENSI LABEL PER PERIODE (POPULASI MODEL, %) ===
periode                   FINAL(2024)  TEST(2023)  TRAIN(<=2021)  VAL(2022)
label                                                                      
Data theft                       30.8        30.8           43.6       29.7
Data theft & Doxing               8.4        12.2           12.8       16.4
Disruption                       48.6        53.1           39.2       37.6
Hijacking with Misuse            74.4        72.2           33.9       48.6
Hijacking without Misuse         10.9        11.3            7.2       20.6
Ransomware                       31.5        29.6            1.6        9.6

[table] t10_missingness_populasi_model -> C:\Users\akbar\orca\projects\PRM-EVALUASI_TEMPORAL\notebook\out\tables\t10_missingness_populasi_model.csv
```

### T10 missingness populasi model — sel ke-43
```
MISSINGNESS PER PERIODE (POPULASI MODEL, %) ===
      periode    n  cyber_conflict_issue_missing_pct  offline_conflict_issue_missing_pct  initiator_category_missing_pct  mitre_initial_access_missing_pct  zero_days_missing_pct  source_disclosure_missing_pct
TRAIN(<=2021) 1545                              33.1                                66.7                            18.0                              94.5                    0.8                            0.3
    VAL(2022)  354                              40.1                                49.4                            27.7                              63.0                    3.1                            2.0
   TEST(2023)  723                              72.6                                79.3                            47.0                              78.6                    1.8                            1.7
  FINAL(2024)  699                              82.5                                85.8                            58.9                              86.1                   14.0                            5.6

[table] t10_missingness_ci_per_persen -> C:\Users\akbar\orca\projects\PRM-EVALUASI_TEMPORAL\notebook\out\tables\t10_missingness_ci_per_persen.csv
```

### T10 jembatan pra vs model 2024 — sel ke-43
```
JEMBATAN: PREVALENSI 2024 PRA-PEMBUANGAN vs POPULASI MODEL ===
                label     periode  pra_pembuangan_pct  populasi_model_pct  selisih_pp
           Ransomware FINAL(2024)                31.4                31.5         0.0
Hijacking with Misuse FINAL(2024)                74.3                74.4         0.1
Selisih kecil (fractions of a pp) berasal dari 93 baris tanpa target/tanggal yang dibuang -- angka LAPORAN memakai kolom populasi_model_pct.
```

### T11 fakta diskusi (roster) — sel ke-112
```
=== FAKTA DISKUSI (dihitung dari perf_df roster v2) ===
                      fakta                                                          nilai
             n_model_roster                                                              8
n_naik_VAL_lalu_turun_final                                                              6
      model_naik_lalu_turun ExtraTrees, HistGB, LightGBM, LinearSVM, RandomForest, XGBoost
            n_monoton_turun                                                              1
        model_monoton_turun                                                     LogReg_OVR
  xgboost/lightgbm/catboost                                                 True/True/True
   chain_main / tabpfn_main                                                    False/False
          importance_method                         permutation importance (Macro F1 drop)
             shap_available                                                          False
```

### T12 claim registry — sel ke-117
```
klaim                                                                 nilai                                                                                hasil
  RULE                                 Macro F1 model terbaik pada VAL(2022)                                                                               0.5192
  RULE                                Macro F1 baseline prevalensi VAL(2022)                                                                               0.0763
  RULE                                  Macro F1 FINAL(2024), tanpa adaptasi                                                                               0.4227
    H1                     H1 RESMI (rolling): slope >= SESOI & CI-bawah > 0                                                                                False
    H1                                  slope decline vs horizon (per tahun)                                                                               0.0123
    H1                                CI 95% block bootstrap (per tahun uji)                                                                   [+0.0044, +0.0205]
    H1  amendmen: unit inferensi = 33 episode (Wilcoxon n=3 mustahil p<0.05)                                                          dicatat di laporan kemajuan
   F-1                                 Temuan masking: mentah monoton turun?                                                                                False
   F-1 Temuan masking: kualitas like-for-like menurun, rata-rata FINAL(2024)                                                                               0.0696
   F-1   Temuan masking: komposisi menutupi penurunan, rata-rata FINAL(2024)                                                                              -0.0428
   F-1        Temuan masking aktif (kualitas>0 & komposisi<0 di semua model)                                                                                 True
   B-1                                Baseline all-ones Macro F1 FINAL(2024)                                                                               0.4681
   B-1                          Model terbaik FINAL(2024) di bawah all-ones?                                                                                 True
    H2                                            Spearman rho shift vs drop                                                                               0.5035
    H2                                                   p-value permutation                                                                               0.1023
    H2                                                    Bootstrap CI bawah                                                                              -0.1825
    H2                                                     Bootstrap CI atas                                                                               0.9197
    H2                                             Effect minimum terdeteksi                                                                               0.7324
    H2                                                           H2 didukung                                                                                False
    H3                          Slice kronologis > slice acak (semua fraksi)                                                                                False
```

### H2 asosiasi shift vs drop — sel ke-75
```
=== H2: ASOSIASI SHIFT vs DROP (n=12) ===
Spearman rho      = 0.5035
p (Spearman)      = 0.0952
p (permutation)   = 0.1023   [10.000 permutasi]
Bootstrap 95% CI  = [-0.1825, 0.9197]
Efek minimum terdeteksi (alpha=.05, power=.8): |rho| = 0.732

H2 didukung? False
Kriteria: CI tidak memuat 0 DAN p_permutation < 0.05 DAN rho > 0.
Jika tidak lulus, H2 TIDAK didukung -- dan itu hasil yang sah untuk dilaporkan.
```
