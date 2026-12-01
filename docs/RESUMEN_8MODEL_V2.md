# Resumen Notebook `EuRepoC_Temporal_Robustness_Research_8model_v2.ipynb`

Sumber: eksekusi notebook v2 (`EXEC OK in 1894s`, 28 Nov 2026). 121 sel (58 kode,
57 ter-eksekusi), 48 klaim terdaftar otomatis di Claim Registry — setiap angka di
bawah berasal dari output sel, bukan ketikan manual.

---

## 1. Kerangka riset

| | |
|---|---|
| **Dataset** | EuRepoC Global Dataset v1.3 — 3.414 × 85 → 3.321 baris model (93 baris tanpa tanggal/label dibuang) |
| **Target** | `incident_type`, multi-label, 6 label |
| **Fitur** | 84 kolom turunan — skenario T1 (early + potentially-delayed); T0 = 54 kolom |
| **Split** | TRAIN ≤2021 (1.545) → VAL 2022 (354) → TEST 2023 (723) → FINAL 2024 (699); murni kronologis |
| **Roster model** | 8: LogReg_OVR, RandomForest, ExtraTrees, HistGB, XGBoost, LightGBM, CatBoost, LinearSVM |
| **Baseline** | majority (0,000), prevalensi-top1 (0,076), **all-ones** (0,409 / 0,480 / 0,468) |
| **Metrik utama** | Macro F1 + CI 95% bootstrap; pendamping: Micro F1, Hamming Loss, AUROC/PR-AUC per label |
| **Seed / lingkungan** | 42 · Python 3.11.9 · sklearn 1.9.1 · xgboost/lightgbm tersedia, shap TIDAK → importance = permutation (Macro F1 drop) |
| **Status 2024** | eksploratif — sudah disentuh eksplorasi, semua hasil 2024 diberi label demikian |

RQ: RQ1 kelayakan prediksi dari informasi awal · RQ2 besarnya pergeseran distribusi ·
RQ3 degradasi vs referensi VAL · RQ4 strategi adaptasi data kecil terbaru ·
RQ5 stabilitas fitur dan pola error.

---

## 2. Kinerja model (Tabel per periode, Macro F1 + CI 95%)

| Model | VAL 2022 | TEST 2023 | FINAL 2024* |
|---|---|---|---|
| **LogReg_OVR** | **0,5192** [0,4900–0,5464] | **0,4943** [0,4764–0,5121] | **0,4227** [0,4022–0,4415] |
| LightGBM | 0,4383 | 0,4690 | 0,3924 |
| XGBoost | 0,4375 | 0,4576 | 0,4022 |
| RandomForest | 0,4147 | 0,4322 | 0,3971 |
| CatBoost | 0,3914 | 0,4247 | 0,4250 |
| HistGB | 0,3904 | 0,4221 | 0,3612 |
| ExtraTrees | 0,3383 | 0,3630 | 0,3421 |
| LinearSVM | 0,2709 | 0,2737 | 0,2434 |
| *all-ones* | 0,4094 | 0,4802 | **0,4681** |
| *prevalensi-top1* | 0,0763 | ~0,079 | ~0,078 |

- Seleksi model **hanya** dari VAL 2022 → LogReg_OVR; 2024 tidak pernah dipakai keputusan.
- **T0 (54 kolom):** 0,4845 / 0,4320 / 0,4053 — skenario T1 selalu ≥ T0 di tiap periode.
- Di FINAL 2024* **8/8 model di bawah all-ones** (0,4681). Di TEST 2023 hanya LogReg
  melampaui all-ones, +0,014 — margin tipis.
- Per-label F1 VAL→FINAL: Data theft 0,500→0,348 · Data theft & Doxing 0,480→0,199 ·
  Disruption 0,619→0,530 · Hijacking w/ Misuse 0,663→0,778 · Hijacking w/o Misuse
  0,494→0,244 · Ransomware 0,359→0,439. Dua label dengan prevalensi **naik** besar
  (Hijacking +25,8 pp, Ransomware +21,9 pp) justru F1-nya naik — sinyal kemudahan
  menebak, bukan model membaik.
- Semua model @threshold-tuned > @0,5 di TEST 2023 (v2-T4; delta pembobotan terbesar
  0,0387).

---

## 3. Pergeseran distribusi

**JSD kombinasi label** (semua pasangan terdeteksi di atas ambang permutasi):

| Pasangan | JSD | CI 95% |
|---|---|---|
| TRAIN↔VAL | 0,1422 | [0,1198–0,1878] |
| VAL↔TEST | 0,1381 | [0,1205–0,1868] |
| TEST↔FINAL | 0,0299 | [0,0279–0,0579] |
| TRAIN↔TEST | 0,3321 | [0,3082–0,3656] |
| TRAIN↔FINAL | 0,3351 | [0,3083–0,3735] |

**C2ST:** AUC isi 0,898 (TRAIN↔VAL), 0,759 (VAL↔TEST); mask (observability) 0,658 —
shift terdeteksi di kedua view.

**Missingness drift** (TRAIN → FINAL, dengan CI 95%):
- `cyber_conflict_issue` 33,1% [0,309–0,353] → 82,7% [0,800–0,853]
- `offline_conflict_issue` 66,9% → 85,8%
- `initiator_category` 18,2% → 59,1%
- `mitre_initial_access` 94,5% → 86,1% (non-monoton: turun ke 63,0% di 2022)
- Kurva per tahun 2015–2024 non-monoton → imputasi tren linear dikesampingkan.


**Prevalensi label** (TRAIN → VAL → TEST → FINAL): Ransomware 1,6→9,6→29,6→31,5%;
Hijacking with Misuse 33,9→48,6→72,2→74,4%. Shift komposisi masif.

---

## 4. Robustness & dekomposisi (temuan inti)

**Dekomposisi drop** (Bagian 19.1) — split total penurunan jadi kualitas like-for-like
vs komposisi label:

| Model (FINAL 2024) | drop total | kualitas | komposisi |
|---|---|---|---|
| LogReg_OVR | +0,0964 | **+0,1336** | −0,0371 |
| RandomForest | +0,0176 | +0,0692 | −0,0516 |

Rata-rata lintas model di FINAL: **kualitas −0,0696** (15 dari 16 pasangan menurun),
**komposisi −0,0428** menutupi, net mentah hanya −0,0314. **Masking aktif di semua
model** (kualitas<0 & komposisi<0): metrik mentah menyembunyikan separuh degradasi.

**Dekomposisi missingness** (19.2): membuang `cyber_conflict_issue` (82,6% kosong di
2024) justru **menaikkan** Macro F1 (+0,0112 di FINAL) → sebagian drop bersifat
mekanis, bukan hilangnya sinyal.

---

## 5. Hipotesis — verdict Claim Registry

| Hipotesis | Verdict | Angka kunci |
|---|---|---|
| **H1** (rolling, ≥SESOI) | ❌ tidak didukung | slope **+0,0123/th** < SESOI 0,02; CI 95% block bootstrap [+0,0044; +0,0205]; 30 episode (test ≤2023); Wilcoxon n=2 mustahil p<0,05 → amendmen ke unit episode dicatat di laporan kemajuan |
| **H2** (shift ↔ drop) | ❌ tidak didukung | ρ Spearman **0,5035**; p-perm **0,1023**; CI [−0,1825; +0,9197] memuat nol; MDE 0,732 > ρ observasi; n = 12 pasangan lipatan (varian sensitivitas, 13 fold) |
| **H3** (adaptasi kronologis) | ⚠️ sebagian | kronologis > slice 2022: **ya di semua fraksi**; kronologis_full > acak: **tidak di fraksi 0,20** (0,5459 vs acak 0,5629); recency > acak tetap ya (0,5736); recency > full: ya di semua fraksi |
| **H4** (stabilitas importance) | ❌ | ρ TRAIN↔VAL 0,786 → VAL↔TEST 0,571 → **TRAIN↔TEST 0,2527**; TEST↔FINAL 0,1827; top-8 overlap TEST↔FINAL 0,75 |
| **H8** (L2−L1 > SESOI) | ✅ didukung | L2−L1 = [0,038; 0,033; 0,027; 0,025] semua > 0,02, di seluruh k |
| **H6** (margin > random) | ❌ | delta −0,023 / −0,015 / −0,006 / −0,020 — margin selection kalah dari random di semua k |
| **F-1** (masking, temuan) | ✅ terbukti | kualitas −0,0696 menutupi komposisi −0,0428, aktif semua model; mentah tidak monoton turun |
| **B-1** (baseline all-ones) | ⚠️ | 0,409/0,480/**0,468**; model terbaik FINAL di bawahnya = True |

---

## 6. Walk-forward & inferensi

- Aturan kelayakan utama (latih ≥150, uji ≥20, tiap label ≥10 positif): **2/24 lipatan
  lolos** → p-value Wilcoxon minimum 2/2² = 0,5 → **inferensi bertumpu pada CI block
  bootstrap**, bukan p-value.
- Varian sensitivitas (label eligible ≥10 positif): 13 fold terhitung (2011–2023),
  Macro F1 0,44–0,73; Wilcoxon Holm n=13, p-min 0,000244 — LogReg signifikan > 7
  pembanding pada varian sensitivitas (p_holm 0,0017–…), tetapi varian ini deskriptif
  karena lipatan berbagi data latih kumulatif (tidak independen).
- Rolling-origin episode utama (test ≤2023): n=30, horizon 1–3. Panel 2024 (eksploratif,
  di luar inferensi): h1 0,5106 · h2 0,4526 · h3 0,4227.

---

## 7. Adaptasi (Bagian 20)

**Sisa 2023 (644 baris presisi-hari; 79 baris presisi-tahun dikeluarkan):**

| fraksi | k | no_adapt | chrono_full | chrono_recency | random | slice_2022 |
|---|---|---|---|---|---|---|
| 0,01 | 6 | 0,4932 | 0,5041 | 0,5057 | 0,4934 | 0,4971 |
| 0,05 | 32 | 0,4972 | 0,5402 | **0,5666** | 0,5342 | 0,4971 |
| 0,10 | 64 | 0,4923 | 0,5433 | **0,5672** | 0,5273 | 0,4958 |
| 0,20 | 129 | 0,4940 | 0,5459 | **0,5736** | 0,5629 | 0,5003 |

**Block bootstrap per bulan — Δ = recency − retrain biasa (sisa 2023):**

| fraksi | Δ | CI (block 1 blk) | CI (block 2) | CI (block 3) |
|---|---|---|---|---|
| 0,01 | +0,0016 | [−0,015; +0,016] | memuat 0 | memuat 0 |
| 0,05 | +0,0264 | [**+0,009**; +0,040] | [+0,007; +0,042] | [−0,000; +0,040] |
| 0,10 | +0,0239 | [−0,004; +0,045] | [+0,005; +0,046] | [+0,010; +0,039] |
| 0,20 | +0,0277 | [+0,009; +0,046] | [+0,014; +0,044] | [+0,018; +0,043] |

CI-bawah melewati margin praktis 0,01 hanya di fraksi 0,20 (block 2–3) dan 0,10
(block 3); **margin 0,02/0,03 tidak terlewati di mana pun** → keunggulan recency di
atas retrain biasa nyata secara lokal tetapi kecil dan sensitif terhadap ukuran blok.

**Tanpa-label (E1):** Z2 ROD rate dipilih di VAL saja (0,3): VAL 0,5353 · TEST 0,5038 ·
FINAL 0,4467 vs model beku 0,4227 — konsisten di seluruh periode. Z1 (koreksi prior EM)
hanya menolong di 2024 (0,4316). Z3 (sentinel-buta) merusak (0,3917).

---

## 8. Analisis pendukung

- **Kalibrasi (Brier skill, VAL):** hanya 4/6 label lebih baik dari prediksi konstan
  prevalensi TRAIN; `Data theft & Doxing` −0,5202 (kalibrasi lemah).
- **Atribusi Shapley (Modul B, lampiran eksploratif di luar RKS):** Tier-1
  φ_Y=−0,0066, φ_M=−0,0091 (sum=ΔM, err 0); Tier-2 err 3,5e-18; CI bootstrap
  mencakup nol; suntikan sintetis D4 gagal sebagian → **status eksploratif**.
  Headroom adaptasi +0,0908 (retrain-CV di target 0,5869 vs model beku 0,4961) —
  konsep drift (Y|X berubah) ada ruangnya.
- **Modul D (RADAR-Route, eksploratif):** routing depth-2 tidak terbentuk (dominan
  tunggal Y) → hasil negatif Tier-3.
- **Sensitivitas:** post-2010 training (1.387 baris) ≈ penuh (0,5268 vs 0,5192 di VAL) —
  data tahun 2000–2010 tidak banyak menolong. Random split 0,5814 vs temporal 0,5192 →
  split acak **menggelembungkan** skor +0,063 (interval acak 30 seed [0,5649–0,5990]).
- **Error FINAL 2024:** FP tertinggi Data theft (0,469) & Ransomware (0,461); FN tertinggi
  Data theft (0,567). Importance FINAL: `initiator_category_p` 0,0177 tertinggi.
- **Audit Zenodo:** 6 record ditemukan → EXTERNAL_VALIDATION = True.

---

## 9. Status & batasan

1. **2024 eksploratif** — semua angka FINAL berstatus eksploratif; uji konfirmatori
   menunggu rilis data berikutnya.
2. **Inferensi rapuh** — hanya 2 lipatan lolos aturan utama; lipatan tidak independen;
   Wilcoxon deskriptif saja.
3. **Margin terhadap all-ones sempit** (maks +0,110 di VAL; +0,014 di TEST) → klaim
   kelayakan harus dibaca relatif ke baseline terkuat, bukan 0,076.
4. **H1/H2 tidak terdukung** — bukan kegagalan riset, tapi hasil sah: penurunan ada
   (+0,0123/th, CI > 0) namun di bawah SESOI, dan asosiasi shift–drop tidak signifikan
   pada n=12.
5. **README.md basi** — angka H1/H2/H3/H4 di README (slope +0,0153; ρ=0,615/p=0,038)
   adalah versi sebelum v2; wajib disinkronkan setelah penguncian hasil.
6. **Belum dikunci** — sesuai laporan kemajuan revisi3, hasil tahap 6–8 masih eksplorasi;
   langkah kritis = verifikasi & penguncian protokol (seleksi model, aturan kelayakan,
   SESOI, ukuran blok) sebelum angka ini sah dilaporkan.

---

*Dihasilkan dari output sel notebook v2 (eksekusi 28 Nov 2026). Angka FINAL(2024) =
eksploratif. Klaim resmi = Claim Registry sel akhir notebook (48 klaim).*