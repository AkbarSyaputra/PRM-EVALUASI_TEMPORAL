// src/data/kendala.ts — kendala metode pada tahap 6.
// Sumber: docs/laporan_kemajuan_revisi3.txt (3.3 dan 4.2, bagian "Kendala dan penyesuaian").

export const kendalaRingkas = {
  tahap: 6,
  judulTahap: 'Evaluasi ketahanan temporal',
  capaian: '6 dari 16 evaluasi (37,5%)',
} as const;

/** Kendala selain dua buntu statistik yang dibahas di badan halaman. */
export const kendalaLain = [
  { judul: 'Fitur meragukan', isi: 'Baru terisi setelah investigasi → T0 dan T1 berdampingan.' },
  { judul: 'Data 2024', isi: 'Sudah terlihat → tahap 6–8 dibatasi ≤2023, 2024 eksploratif.' },
  { judul: 'Validasi kecil', isi: '354 insiden → kalibrasi masuk daftar keterbatasan.' },
  { judul: 'Komputasi', isi: 'Dua model bertambah → ruang cari dibatasi, hasil disimpan.' },
] as const;
