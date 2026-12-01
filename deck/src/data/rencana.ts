// src/data/rencana.ts — linimasa sisa tahap (halaman 9) + kegiatan Tabel 6.1.
// Sumber: docs/laporan_kemajuan_revisi3.txt Tabel 6.1 dan 6.2.

export interface Kegiatan {
  no: number;
  nama: string;
  capaian: string;
  rencana: string;
  waktu: string;
  penanggungJawab: string;
}

export const rencanaKegiatan: Kegiatan[] = [
  {
    no: 1,
    nama: 'Verifikasi dan penguncian hasil eksplorasi',
    capaian: 'Delapan model telah dibangun; hasil tahap 6–8 masih eksploratif',
    rencana:
      'Memverifikasi keluaran notebook terhadap tabel sumber, mengunci protokol (seleksi model, aturan kelayakan lipatan, SESOI, dan ukuran blok), lalu menetapkan hasil yang dilaporkan',
    waktu: 'Minggu 1',
    penanggungJawab: 'Akbar Syaputra',
  },
  {
    no: 2,
    nama: 'Evaluasi ketahanan temporal',
    capaian: '6 dari 16 evaluasi (37,5%)',
    rencana:
      'Menyelesaikan 10 evaluasi tersisa pada skenario T0 dan T1 (termasuk dua model baru), lalu menambahkan walk-forward sampai tahun uji 2023, interval kepercayaan block bootstrap, serta AUROC dan PR-AUC per label',
    waktu: 'Minggu 1–2',
    penanggungJawab: 'Akbar Syaputra',
  },
  {
    no: 3,
    nama: 'Pengujian strategi adaptasi',
    capaian: '0% (belum dilaksanakan)',
    rencana:
      'Membandingkan pelatihan ulang biasa dengan pelatihan ulang berbobot data terbaru pada irisan kronologis 1, 5, 10, dan 20% dari 644 baris 2023 yang bertanggal-hari, dengan pembanding irisan acak dan irisan 2022, lalu mengukur pemulihan Macro F1',
    waktu: 'Minggu 3',
    penanggungJawab: 'Akbar Syaputra',
  },
  {
    no: 4,
    nama: 'Analisis stabilitas fitur dan evaluasi statistik',
    capaian: '0% (belum dilaksanakan)',
    rencana:
      'Membandingkan importance fitur antarperiode untuk setiap model, lalu menjalankan evaluasi statistik yang sudah disesuaikan',
    waktu: 'Minggu 4',
    penanggungJawab: 'Akbar Syaputra',
  },
  {
    no: 5,
    nama: 'Pengujian akhir dan penyimpulan',
    capaian: '0% (menunggu tahap 7 dan 8)',
    rencana:
      'Menjalankan uji akhir pada data 2024 satu kali setelah model, ambang, dan strategi dibekukan; berstatus konfirmatori hanya jika 2024 belum dipakai untuk keputusan, jika tidak dilaporkan eksploratif',
    waktu: 'Minggu 5',
    penanggungJawab: 'Akbar Syaputra',
  },
  {
    no: 6,
    nama: 'Laporan akhir',
    capaian: '0%',
    rencana:
      'Menyusun laporan akhir dari Bab 1 sampai 6 yang telah diperbarui dengan hasil tahap 6 sampai 9',
    waktu: 'Minggu 4–5',
    penanggungJawab: 'Nafisa Raihana',
  },
  {
    no: 7,
    nama: 'Draf artikel ilmiah',
    capaian: 'Kerangka dan bagian metode serta hasil tahap 1–5 sudah tersusun',
    rencana:
      'Melengkapi bagian hasil tahap 6–9, pembahasan, dan kesimpulan, lalu memverifikasi daftar pustaka',
    waktu: 'Minggu 4–5',
    penanggungJawab: 'Alya Rosalinda',
  },
  {
    no: 8,
    nama: 'Akun media sosial',
    capaian: '27 postingan',
    rencana:
      'Mengunggah tiga seri konten (dataset, audit data, prapemrosesan), lalu seri hasil model dan pergeseran data',
    waktu: 'Minggu 2–5',
    penanggungJawab: 'Alya Rosalinda',
  },
];

/** Enam minggu kerja pada linimasa (6.2: minggu 6 dicadangkan untuk perbaikan). */
export const mingguKerja = [
  { minggu: 'Minggu 1', isi: 'Verifikasi hasil eksplorasi · tahap 6 dimulai', status: 'berjalan' },
  { minggu: 'Minggu 2', isi: 'Tahap 6 diselesaikan · seri media sosial lanjut', status: 'rencana' },
  { minggu: 'Minggu 3', isi: 'Tahap 7: pengujian strategi adaptasi', status: 'rencana' },
  { minggu: 'Minggu 4', isi: 'Tahap 8: stabilitas fitur & evaluasi statistik · laporan akhir mulai', status: 'rencana' },
  { minggu: 'Minggu 5', isi: 'Tahap 9: pengujian akhir & penyimpulan · draf artikel lengkap', status: 'rencana' },
  { minggu: 'Minggu 6', isi: 'Perbaikan dan pemeriksaan angka (cadangan)', status: 'cadangan' },
] as const;