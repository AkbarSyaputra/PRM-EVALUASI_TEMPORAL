// src/data/meta.ts — identitas laporan & penelitian.

export const meta = {
  judul: 'Evaluasi Temporal Robustness dan Strategi Adaptasi Model Klasifikasi Insiden Siber Global dengan Data Terbatas',
  subjudul:
    'Dataset EuRepoC v1.3 · klasifikasi multilabel jenis insiden · pembagian temporal',
  badge: 'Laporan Kemajuan',
  tahunLaporan: '2026',
  dataset: 'EuRepoC Global Dataset of Cyber Incidents v1.3 (3.414 insiden, 85 kolom)',
} as const;

export interface PageDef {
  no: number;
  judul: string;
}

/** Urutan halaman presentasi (10 halaman). */
export const pages: PageDef[] = [
  { no: 1, judul: 'Sampul' },
  { no: 2, judul: 'Tim dan Dosen Pendamping' },
  { no: 3, judul: 'Bagan Alur Penelitian' },
  { no: 4, judul: 'Laporan Kemajuan' },
  { no: 5, judul: 'Kendala Tahap 6' },
  { no: 6, judul: 'Model Lama vs Baru' },
  { no: 7, judul: 'Data Penting' },
  { no: 8, judul: 'Solusi dan Strategi' },
  { no: 9, judul: 'Rencana Lanjutan' },
  { no: 10, judul: 'Penutup' },
];