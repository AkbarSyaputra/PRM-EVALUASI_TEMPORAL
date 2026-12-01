# Data Presentasi — PRM-RE Evaluasi Temporal

Satu halaman per bagian. Angka desimal memakai koma, dua sampai empat digit. Semua angka berasal dari `docs/laporan_kemajuan_revisi3.txt` dan `notebook/out/tables/*.csv` (seed 42).

## 1. Tim — halaman 2

| Nama | Peran | Kontribusi |
|---|---|---|
| Akbar Syaputra (250109035 / 2025) | Ketua Tim | Penambahan model dan tahap 6–9 |
| Nafisa Raihana (250109053 / 2025) | Anggota | Laporan akhir |
| Alya Rosalinda (250309036 / 2025) | Anggota | Draf artikel dan media sosial |
| Ratih Hafsarah M., S.Kom., M.Kom. | Dosen Pendamping | Pembimbing riset mahasiswa |

Institusi: Politeknik Negeri Cilacap, Prodi Sarjana Terapan Rekayasa Keamanan Siber, Tim PRM-RE, 2026.

Foto `akbar.png`, `nafisa.png`, `alya.png`, `dosen.png` belum ada di repo; `public/team/` belum dibuat. Logo kampus tidak ditemukan. Peran lengkap Nafisa dan Alya masih placeholder di `team.ts`.

## 2. Tahap dan progres — halaman 3–4

| No | Tahap | Target | Realisasi | Capaian |
|---|---|---|---|---|
| 1 | Persiapan dan pemeriksaan data | 3.414 insiden | 3.414 insiden | 100% |
| 2 | Prapemrosesan data | 6 label target | 6 label target | 100% |
| 3 | Pembagian temporal | 4 partisi | 4 partisi | 100% |
| 4 | Pembangunan dan perbandingan model | 8 model | 8 model | 100% |
| 5 | Analisis perubahan distribusi | 3 periode | 3 periode | 100% |
| 6 | Evaluasi ketahanan temporal | 16 evaluasi | 6 evaluasi | 37,5% |
| 7 | Pengujian strategi adaptasi | 2 strategi | 0 | 0% |
| 8 | Analisis stabilitas fitur dan evaluasi statistik | 8 model | 0 | 0% |
| 9 | Pengujian akhir dan penyimpulan | 3 hipotesis | 0 | 0% |

Rata-rata capaian 60% (Tabel 4.1) atau 59,7% (Bab 6.1). Selesai 5 tahap, berjalan 1, belum 3.

Alur metode: 11 tahap T1–T11. Versi awal 6 model; versi terbaru 8 model ditambah 22 metode baru (aturan kelayakan lipatan, AUROC per label, C2ST 4 tampilan, pembobotan setara, 30 seed acak, dan lain-lain). Gambar: `docs/aset/bagan1_v6.png` dan `docs/aset/bagan2_v8.png`.

Rancangan awal proposal: 5 model sesuai RKS, uji Wilcoxon berpasangan pada 3 periode atau 5 model, hipotesis H1 penurunan kinerja dan H2 recency weighting. Hasil akhir: 8 model, unit inferensi diganti insiden dalam blok waktu, hipotesis menjadi H1 ketahanan temporal, H2 asosiasi pergeseran, H3 adaptasi.

## 3. Kendala dan solusi — halaman 5 dan 8

| Kendala | Solusi |
|---|---|
| Wilcoxon 3 periode atau 5 model: p minimum 0,25 dan 0,0625, ambang 0,05 mustahil | Unit inferensi menjadi insiden dalam blok waktu, block bootstrap 95%, ukuran efek; Wilcoxon hanya deskriptif |
| Aturan kelayakan hanya meloloskan 2 dari 13 lipatan (p minimum 0,5) | Inferensi memakai interval kepercayaan; varian 13 lipatan dilaporkan deskriptif |
| Data 2024 sudah tersentuh eksplorasi | Tahap 6–8 dibatasi sampai 2023, hasil 2024 diberi status eksploratif |
| Fitur meragukan baru terisi setelah investigasi | Skenario T0 dan T1 dilaporkan berdampingan |
| Beban komputasi naik setelah dua model ditambah | Ruang pencarian dibatasi, hasil antara disimpan, sewa Colaboratory Pro |
| Validasi hanya 354 insiden (2022) | Kalibrasi dan uji lintas repositori masuk daftar keterbatasan |

Solusi lain yang sudah jalan: pembobotan kelas diseragamkan (5 model bobot seimbang, 3 boosting disesuaikan), ambang per label untuk semua 8 model, pengulangan 30 seed acak, AUROC dan PR-AUC per label. Tidak ada perubahan solusi setelah revisi 3.

## 4. Perbandingan model — halaman 6

Macro F1 skenario T1, dan selisih terhadap all-ones.

| Model | VAL 2022 | TEST 2023 | FINAL 2024 | Δ VAL | Δ TEST | Δ FINAL |
|---|---|---|---|---|---|---|
| Logistic Regression | 0,519 | 0,494 | 0,423 | +0,110 | +0,014 | −0,045 |
| LightGBM | 0,438 | 0,469 | 0,392 | +0,029 | −0,011 | −0,076 |
| XGBoost | 0,438 | 0,458 | 0,402 | +0,028 | −0,023 | −0,066 |
| Random Forest | 0,415 | 0,432 | 0,397 | +0,005 | −0,048 | −0,071 |
| CatBoost | 0,391 | 0,425 | 0,425 | −0,018 | −0,056 | −0,043 |
| HistGradientBoosting | 0,390 | 0,422 | 0,361 | −0,019 | −0,058 | −0,107 |
| Extra Trees | 0,338 | 0,363 | 0,342 | −0,071 | −0,117 | −0,126 |
| Linear SVM | 0,271 | 0,274 | 0,243 | −0,138 | −0,207 | −0,225 |
| All-ones | 0,409 | 0,480 | 0,468 | — | — | — |
| Prevalensi tertinggi | 0,076 | 0,079 | 0,078 | — | — | — |
| Aturan mayoritas | 0,000 | 0,000 | 0,000 | — | — | — |

CI 95% bootstrap: Logistic Regression VAL 0,490–0,546; TEST 0,476–0,512; FINAL 0,401–0,443.

Roster lama berisi enam model: LogReg, RF, ET, HistGB, XGBoost, LightGBM. Empat di antaranya identik dengan v2; HistGB dan XGBoost berubah karena penyeragaman pembobotan (XGBoost FINAL 0,388 → 0,402). CatBoost dan Linear SVM adalah tambahan.

AUROC makro Logistic Regression VAL 0,740, PR-AUC 0,454. Rincian per label ada di `t05_auroc_prauc_per_label_semua_model.csv`.

## 5. Data penting — halaman 7

| Data | Angka kunci |
|---|---|
| Prevalensi Ransomware | 1,6% (≤2021) → 9,6% (2022) → 29,6% (2023) → 31,5% (2024) |
| Prevalensi Hijacking with Misuse | 33,9% → 48,6% → 72,2% → 74,4% |
| Data kosong 2024 | cyber_conflict_issue 82,5%; offline_conflict_issue 85,8%; initiator_category 58,9%; zero_days 14,0% |
| Pergeseran JSD rata-rata | TRAIN–VAL 0,024; TRAIN–TEST 0,033; TRAIN–FINAL 0,039; VAL–TEST 0,019; TEST–FINAL 0,006 |
| Pergeseran PSI rata-rata | TRAIN–VAL 0,145; TRAIN–TEST 0,225; TRAIN–FINAL 0,262; VAL–TEST 0,116; TEST–FINAL 0,035 |
| C2ST AUC | TRAIN–VAL 0,90; TRAIN–TEST 0,95; TRAIN–FINAL 0,95; VAL–TEST 0,76; TEST–FINAL 0,66 (tidak terdeteksi) |
| T0 vs T1 (LogReg) | 0,484 / 0,432 / 0,405 vs 0,519 / 0,494 / 0,423 |
| Acak vs temporal | 0,582 (30 seed, CI 0,565–0,599) vs 0,519 (CI 0,490–0,546) |
| Walk-forward | 2 dari 24 lipatan lolos aturan utama; varian sensitivitas 13 lipatan |
| Baris dibuang | 93 baris; Disruption 12,9% pada baris dibuang vs 44,1% dipakai; Hijacking with Misuse 67,7% vs 52,3% |
| Ambang per label | Macro F1 naik 0,024–0,280; Linear SVM 0,271 → 0,551 pada VAL |
| Kolom turunan T0 | 54 kolom dari 4 kolom mentah |

Kolom fitur: 84 kolom T1, 54 kolom T0, 6 label. Partisi: TRAIN 1.545, VALIDATION 354, TEST 723, FINAL 699.

## 6. Rencana lanjutan — halaman 9

| Minggu | Isi | Penanggung jawab |
|---|---|---|
| 1 | Verifikasi hasil eksplorasi, tahap 6 dimulai | Akbar |
| 2 | Tahap 6 selesai, media sosial lanjut | Akbar, Alya |
| 3 | Tahap 7 strategi adaptasi | Akbar |
| 4 | Tahap 8 stabilitas fitur dan evaluasi statistik, laporan akhir mulai | Akbar, Nafisa |
| 5 | Tahap 9 pengujian akhir, draf artikel lengkap | Akbar, Alya |
| 6 | Perbaikan dan pemeriksaan angka (cadangan) | Tim |

Tanggal kalender belum ada di repo. Bila mulai Senin 30 November 2026: minggu 1 = 30 Nov–6 Des, minggu 2 = 7–13 Des, minggu 3 = 14–20 Des, minggu 4 = 21–27 Des, minggu 5 = 28 Des–3 Jan, minggu 6 = 4–10 Jan 2027.

Luaran: laporan kemajuan 100%, laporan akhir 0%, draf artikel 30%, media sosial 35% (27 postingan). Cut-off EuRepoC v1.3 belum tercatat; acuan yang ada hanya tanggal akses 28 November 2026.

## 7. Penutup — halaman 10

1. Tahap 1–5 selesai, tahap 6 berjalan 37,5% (6 dari 16 evaluasi), tahap 7–9 menunggu.
2. Sinyal fitur tahap awal ada tetapi lemah: 4 dari 8 model mengalahkan all-ones di VAL 2022, 1 dari 8 di TEST 2023, 0 dari 8 di FINAL 2024.
3. Kesimpulan bertumpu pada interval kepercayaan dan ukuran efek, bukan uji signifikansi; Wilcoxon hanya pelengkap deskriptif.

Satu pesan penutup: model dapat memakai informasi awal, tetapi marginnya tipis dan mengecil seiring waktu, sejalan dengan pergeseran label dan kekosongan data.

## Yang perlu diisi

- Foto empat orang dan logo kampus.
- Peran singkat Nafisa dan Alya.
- Tanggal mulai kegiatan untuk kalender minggu 1–6.
- Cut-off EuRepoC v1.3.
