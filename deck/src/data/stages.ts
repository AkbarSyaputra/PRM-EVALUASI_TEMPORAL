// src/data/stages.ts — kemajuan sembilan tahapan.
// Sumber: docs/laporan_kemajuan_revisi3.txt, Tabel 4.1 dan Bab 6.1 (angka apa adanya).

export type StageStatus = 'done' | 'running' | 'pending';

export interface Stage {
  no: number;
  nama: string;
  target: string;
  realisasi: string;
  /** Persentase capaian sesuai sumber teks laporan (Tabel 4.1). */
  capaian: number;
  keterangan: string;
  status: StageStatus;
}

export const stages: Stage[] = [
  {
    no: 1,
    nama: 'Persiapan dan pemeriksaan data',
    target: '3.414 insiden',
    realisasi: '3.414 insiden',
    capaian: 100,
    keterangan: 'Dataset siap digunakan',
    status: 'done',
  },
  {
    no: 2,
    nama: 'Prapemrosesan data',
    target: '6 label target',
    realisasi: '6 label target',
    capaian: 100,
    keterangan: 'Matriks fitur dan target terbentuk',
    status: 'done',
  },
  {
    no: 3,
    nama: 'Pembagian temporal',
    target: '4 partisi',
    realisasi: '4 partisi',
    capaian: 100,
    keterangan: 'Tanpa tumpang tindih',
    status: 'done',
  },
  {
    no: 4,
    nama: 'Pembangunan dan perbandingan model',
    target: '8 model',
    realisasi: '8 model',
    capaian: 100,
    keterangan: 'Delapan model selesai dibangun',
    status: 'done',
  },
  {
    no: 5,
    nama: 'Analisis perubahan distribusi',
    target: '3 periode',
    realisasi: '3 periode',
    capaian: 100,
    keterangan: 'JSD, PSI, dan C2ST (TRAIN terhadap VALIDATION, TEST, FINAL)',
    status: 'done',
  },
  {
    no: 6,
    nama: 'Evaluasi ketahanan temporal',
    target: '16 evaluasi',
    realisasi: '6 evaluasi',
    capaian: 37.5,
    keterangan: '8 model × 2 skema (TEST 2023 dan walk-forward); teks laporan: 37,5% (6 dari 16); Tabel 4.1 memuat 37',
    status: 'running',
  },
  {
    no: 7,
    nama: 'Pengujian strategi adaptasi',
    target: '2 strategi',
    realisasi: '0',
    capaian: 0,
    keterangan: 'Belum dilaksanakan',
    status: 'pending',
  },
  {
    no: 8,
    nama: 'Analisis stabilitas fitur dan evaluasi statistik',
    target: '8 model',
    realisasi: '0',
    capaian: 0,
    keterangan: 'Belum dilaksanakan',
    status: 'pending',
  },
  {
    no: 9,
    nama: 'Pengujian akhir dan penyimpulan',
    target: '3 hipotesis',
    realisasi: '0',
    capaian: 0,
    keterangan: 'Menunggu tahap 7 dan 8',
    status: 'pending',
  },
];

/** Rata-rata capaian: dua angka yang tercantum di sumber. */
export const rataRata = {
  tabel41: '60',
  bab61: '59,7',
  satuan: '%',
  ket:
    'Rata-rata aritmetika sembilan tahapan dengan bobot sama. Tabel 4.1 memuat 60%; Bab 6.1 memuat 59,7%.',
} as const;
