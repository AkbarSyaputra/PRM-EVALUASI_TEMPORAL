// src/data/solusi.ts — sembilan kendala dan penawarnya (halaman 8).
// Sumber: docs/laporan_kemajuan_revisi3.txt 3.3 "Strategi pemaksimalan hasil",
// 4.2 "Kendala dan penyesuaian", 6.2 "Antisipasi kendala".

export interface Solusi {
  no: number;
  masalah: string;
  solusi: string;
  status: 'selesai' | 'berjalan' | 'rencana';
}

export const solusiList: Solusi[] = [
  { no: 1, masalah: 'Ambang 0,5 membunuh label langka', solusi: 'Ambang per label untuk 8 model', status: 'berjalan' },
  { no: 2, masalah: 'Pembobotan kelas tidak seragam', solusi: 'sample_weight seimbang di semua model', status: 'selesai' },
  { no: 3, masalah: 'Kinerja turun pada data baru', solusi: 'Retrain berbobot, λ = 0,3', status: 'rencana' },
  { no: 4, masalah: 'Split acak bocor waktu', solusi: '30 seed + catatan kebocoran', status: 'selesai' },
  { no: 5, masalah: 'Fitur meragukan baru terisi belakangan', solusi: 'Skenario T0 dan T1 berdampingan', status: 'selesai' },
  { no: 6, masalah: 'Macro F1 buta per label', solusi: 'AUROC + PR-AUC per label', status: 'berjalan' },
  { no: 7, masalah: 'Data 2024 sudah terlihat', solusi: 'Batas ≤2023, 2024 eksploratif', status: 'berjalan' },
  { no: 8, masalah: 'Uji statistik awal buntu', solusi: 'Block bootstrap + ukuran efek', status: 'berjalan' },
  { no: 9, masalah: 'Komputasi membengkak', solusi: 'Ruang cari dibatasi, hasil disimpan', status: 'berjalan' },
];
