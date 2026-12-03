# Checklist Kontrol Notebook — EuRepoC Temporal Robustness

Terakhir diperbarui: 2026-12-02 · Versi notebook: **v4 (kode diubah, belum di-execute ulang)**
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
| Narasi Discussion/Conclusion disinkronkan dengan output | ✅ selesai |
| Notebook dijalankan penuh tanpa error | ✅ selesai |
| Ganti model utama ke hasil seleksi bebas-threshold | 🟡 kode diganti (LightGBM, PR-AUC VAL); **re-run penuh + sinkron angka narasi belum** |
| Coding lag / group leakage | ⬜ belum |
| Pecah Modul B/C/D dari sel besar | ⬜ belum |
| Terjemahan Inggris + manuskrip | ⬜ belum |
| Freeze + FINAL sekali jalan | ⬜ belum |

---

## 2. Tahap A — Selesaikan keputusan model (prioritas 1)

- [x] Putuskan model utama: **LightGBM** (PR-AUC VAL tertinggi) atau tetap LogReg (F1@0,5). Catat alasan di notebook.
  - Fakta: LightGBM vs LogReg di TEST ΔPR-AUC +0,027, CI [0,000; 0,056]; vs XGBoost/HistGB tidak berbeda.
- [x] Ubah `best_model_name` ke keputusan di atas (sel Bagian 16 + `assert` di 24.1).
- [ ] Jalankan ulang Bagian 19–26 penuh (adaptasi, importance, error analysis). *Eksekusi di cloud 2-core terlalu lambat (>20 mnt, macet di sel plot adaptasi); jalankan di mesin lokal.*
- [ ] Perbarui angka Discussion/Conclusion; sel `assert` konsistensi harus lulus.
- [ ] Jadikan AUROC/PR-AUC metrik utama di tabel dan gambar; Macro F1@0,5 sebagai pendamping.

## 3. Tahap B — Inferensi yang jujur

- [ ] Walk-forward: hanya 2/24 lipatan lolos → turunkan jadi **deskriptif**; hapus klaim signifikansi Wilcoxon n=2.
- [ ] H2 (shift vs drop): ρ=0,50, p=0,10 → tulis sebagai **tidak konklusif** (sudah di teks; cek konsisten di abstrak).
- [ ] Tambahkan CI bootstrap pada kontrol adaptasi 20.1 (saat ini satu pemisahan tanpa CI).
- [ ] Tetapkan 1 hasil primer + label sisanya "eksploratif"; atau koreksi multiple testing.

## 4. Tahap C — Ancaman validitas (maks. 2 analisis, lalu stop)

- [ ] **Coding lag:** bandingkan insiden 2023–2024 dengan lag pengodean sama (atau uji sensitivitas membuang insiden terbaru).
- [ ] **Group leakage:** cek near-duplicate/aktor sama lintas TRAIN–TEST; laporkan hasil, jangan perluas.
- [ ] Jika salah satu butuh > 1 hari → cukup tulis sebagai Limitations.

## 5. Tahap D — Kebersihan notebook

- [ ] Pindahkan kode Modul B/C/D dari sel Bagian 18 dan sel plot adaptasi ke notebook lampiran terpisah.
- [ ] Hapus sisa jargon revisi: "v2 Task", "S1.x", "LEAKAGE FIX", "draf lama", "Diperbaiki".
- [ ] Hapus rujukan internal ("RKS", "laporan kemajuan").
- [ ] Satu sel konfigurasi di atas (seed, path via env var, daftar paket + versi).
- [ ] `requirements.txt` dengan versi terkunci.
- [ ] Notebook jalan dari nol (`nbconvert --execute`) tanpa error di mesin bersih.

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
