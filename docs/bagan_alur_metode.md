# Alur Metode Penelitian — 2 Versi

**Inti:** satu alur 11 tahap (T1→T11); setiap tahap punya daftar metode yang menempel sebagai simpul turunan — semua metode ada di dalam flow. Versi lama = 6 model pre-v2; versi baru = 8 model + enhancement (⭐ / kotak kuning). Angka dari eksekusi notebook v2 (seed 42).

---

## Bagan 1 — Versi lama (6 model)

```mermaid
flowchart TD
    T1["T1 · QA Data"] --> M1a["audit 3.414 × 85 · cek duplikat · kolom kosong"]
    T2["T2 · Prapemrosesan"] --> M2a["token missing → sentinel MISSING_*"]
    T2 --> M2b["dedup kanonik · multi-hot 4 fitur multinilai"]
    T2 --> M2c["region top-12 dari TRAIN · penanda presisi tanggal"]
    T3["T3 · Split Temporal"] --> M3a["holdout temporal TRAIN/VAL/TEST/FINAL = 3.321"]
    T3 --> M3b["buang baris tanpa tanggal/tanpa label (93)"]
    T4["T4 · Baseline"] --> M4a["mayoritas · prevalensi-top1 · all-ones · 3 sel terpisah"]
    T5["T5 · Pemodelan"] --> M5a["6 model: LogReg · RF · ET · HistGB · XGB · LGBM"]
    T5 --> M5b["Chain_LogReg opsional · class_weight sebagian model"]
    T5 --> M5c["OneHot min_frequency=10 · fit di TRAIN"]
    T6["T6 · Evaluasi"] --> M6a["Macro/Micro/Weighted F1 · Hamming · P/R makro"]
    T6 --> M6b["ambang per label: hanya model terbaik · VAL saja"]
    T7["T7 · Ketahanan"] --> M7a["walk-forward 13 fold · tanpa aturan kelayakan"]
    T7 --> M7b["Wilcoxon tunggal LogReg vs ExtraTrees"]
    T7 --> M7c["rolling-origin 33 episode (memuat 2024) · H1"]
    T8["T8 · Pergeseran"] --> M8a["JSD basis 2 + PSI · 4 pasangan periode"]
    T8 --> M8b["C2ST 3 tampilan: isi · mask · gabungan"]
    T8 --> M8c["H2: Spearman + permutation 10.000 · 12 pasangan"]
    T9["T9 · Adaptasi"] --> M9a["retrain biasa vs bobot tetap 5× kronologis"]
    T9 --> M9b["Modul C: Z0–Z3 tanpa label · L1–L3 berlabel"]
    T10["T10 · Acak"] --> M10a["split acak 80/20 · 1 seed"]
    T11["T11 · Final"] --> M11a["FINAL 2024 dievaluasi · claim registry"]
    T11 --> M11b["ekspor manual · tanpa tabel CSV terpusat"]
    classDef stage fill:#e8eef7,stroke:#4878A8,color:#1a1a1a,stroke-width:2px;
    classDef meth fill:#ffffff,stroke:#8aa3c4,color:#333,stroke-width:1px;
    class T1,T2,T3,T4,T5,T6,T7,T8,T9,T10,T11 stage;
    class M1a,M2a,M2b,M2c,M3a,M3b,M4a,M5a,M5b,M5c,M6a,M6b,M7a,M7b,M7c,M8a,M8b,M8c,M9a,M9b,M10a,M11a,M11b meth;
```

---

## Bagan 2 — Versi terbaru (8 model + enhancement ⭐)

```mermaid
flowchart TD
    T1["T1 · QA Data"] --> M1a["audit 3.414 × 85 · cek duplikat · kolom kosong"]
    T2["T2 · Prapemrosesan"] --> M2a["token missing → sentinel MISSING_*"]
    T2 --> M2b["dedup kanonik · multi-hot 4 fitur multinilai"]
    T2 --> M2c["region top-12 dari TRAIN · penanda presisi tanggal"]
    T2 --> M2d["⭐ T0_COLS global 54 kolom · assert turunan per kolom mentah"]
    T2 --> M2e["⭐ date_precision_year_only EXCLUDE + alasan"]
    T3["T3 · Split Temporal"] --> M3a["holdout temporal TRAIN/VAL/TEST/FINAL = 3.321"]
    T3 --> M3b["buang baris tanpa tanggal/tanpa label (93)"]
    T3 --> M3c["⭐ konsistensi populasi model · tabel komposisi dibuang + jembatan"]
    T4["T4 · Baseline"] --> M4a["mayoritas · prevalensi-top1 · all-ones · 3 sel terpisah"]
    T4 --> M4b["⭐ 1 tabel gabungan + Δ tiap model − all-ones"]
    T5["T5 · Pemodelan"] --> M5a["6 model: LogReg · RF · ET · HistGB · XGB · LGBM"]
    T5 --> M5b["Chain_LogReg opsional · class_weight sebagian model"]
    T5 --> M5c["OneHot min_frequency=10 · fit di TRAIN"]
    T5 --> M5d["⭐ +CatBoost + LinearSVM terkalibrasi · Chain → flag HAS_CHAIN_MAIN"]
    T5 --> M5e["⭐ pembobotan setara sample_weight balanced · tabel sebelum/sesudah"]
    T6["T6 · Evaluasi"] --> M6a["Macro/Micro/Weighted F1 · Hamming · P/R makro"]
    T6 --> M6b["ambang per label: hanya model terbaik · VAL saja"]
    T6 --> M6c["⭐ ambang per label semua 8 model · @0.5 vs @tuned"]
    T6 --> M6d["⭐ CI 95% bootstrap per model × 3 split"]
    T6 --> M6e["⭐ AUROC + PR-AUC per label & makro"]
    T7["T7 · Ketahanan"] --> M7a["walk-forward 13 fold · tanpa aturan kelayakan"]
    T7 --> M7b["Wilcoxon tunggal LogReg vs ExtraTrees"]
    T7 --> M7c["rolling-origin 33 episode (memuat 2024) · H1"]
    T7 --> M7d["⭐ aturan kelayakan latih≥150 · uji≥20 · ≥10 pos/label → 2 fold"]
    T7 --> M7e["⭐ varian sensitivitas label eligible → 13 fold"]
    T7 --> M7f["⭐ Wilcoxon best vs 7 + koreksi Holm · 2 varian"]
    T7 --> M7g["⭐ 30 episode ≤2023 · 2024 → panel eksploratif"]
    T8["T8 · Pergeseran"] --> M8a["JSD basis 2 + PSI · 4 pasangan periode"]
    T8 --> M8b["C2ST 3 tampilan: isi · mask · gabungan"]
    T8 --> M8c["H2: Spearman + permutation 10.000 · 12 pasangan"]
    T8 --> M8d["⭐ pasangan ke-5: TRAIN vs TEST · ringkasan lintas fitur mentah"]
    T8 --> M8e["⭐ C2ST 4 tampilan: + isi tanpa sentinel MISSING_"]
    T8 --> M8f["⭐ kurva missingness per tahun 2015–2024"]
    T8 --> M8g["⭐ H2 pake varian eligible-labels · 12 pasangan"]
    T9["T9 · Adaptasi"] --> M9a["retrain biasa vs bobot tetap 5× kronologis"]
    T9 --> M9b["Modul C: Z0–Z3 tanpa label · L1–L3 berlabel"]
    T9 --> M9c["⭐ recency kontinu w=exp(−λ·umur) · λ=0,3 · 5× → sensitivitas"]
    T9 --> M9d["⭐ block bootstrap pasangan per bulan · blok 1/2/3 · margin 0,01/0,02/0,03 · n=1.000"]
    T10["T10 · Acak"] --> M10a["split acak 80/20 · 1 seed"]
    T10 --> M10b["⭐ 30 seed + interval 95% vs temporal VAL + CI · catatan kebocoran waktu"]
    T11["T11 · Final"] --> M11a["FINAL 2024 dievaluasi · claim registry"]
    T11 --> M11b["ekspor manual · tanpa tabel CSV terpusat"]
    T11 --> M11c["⭐ daftar akurat bagian menyentuh 2024 · registry 48 klaim"]
    T11 --> M11d["⭐ save_table → 30 CSV · 19 figur · hasil_untuk_laporan.md"]
    classDef stage fill:#fff3d6,stroke:#d99a1a,color:#1a1a1a,stroke-width:2px;
    classDef lama fill:#e8eef7,stroke:#4878A8,color:#1a1a1a,stroke-width:1px;
    classDef baru fill:#ffffff,stroke:#d99a1a,color:#333,stroke-width:1px,stroke-dasharray: 4 3;
    class T1 stage;
    class T2,T3,T4,T5,T6,T7,T8,T9,T10,T11 stage;
    class M1a,M2a,M2b,M2c,M3a,M3b,M4a,M5a,M5b,M5c,M6a,M6b,M7a,M7b,M7c,M8a,M8b,M8c,M9a,M9b,M10a,M11a,M11b lama;
    class M2d,M2e,M3c,M4b,M5d,M5e,M6c,M6d,M6e,M7d,M7e,M7f,M7g,M8d,M8e,M8f,M8g,M9c,M9d,M10b,M11c,M11d baru;
```

---

## Legenda

- **Kotak tebal (kuning di bagan 2)** = tahap utama, urut T1→T11.
- **Kotak putih tipis** = metode yang dipakai di tahap itu — semuanya berada di dalam flow.
- **Garis putus-putus + ⭐** = metode baru hasil enhancement v2 (versi lama tidak punya simpul ini).
- Garis biru solid tanpa ⭐ = metode yang sudah ada sejak versi 6 model (identik di kedua bagan).
- Seluruh metode lama selalu ikut di bagan 2 — tidak ada yang dihapus, hanya ditambah.

---

## Metode inti (berlaku di kedua versi)

Split temporal holdout · sentinel eksplisit + multi-hot · **Macro F1** utama · JSD/PSI/C2ST untuk P(X) & P(Y) · walk-forward + rolling-origin (H1, SESOI 0,02) · Spearman + permutation 10.000 (H2) · block bootstrap · **Wilcoxon nonparametrik tanpa uji normalitas** (n < 50, power rendah) · seed 42 · **2024 tidak dipakai untuk keputusan**.