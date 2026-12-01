// src/data/team.ts — tim & dosen pendamping. Ubah di sini.
// Foto: taruh PNG transparan di public/team/ (akbar.png, nafisa.png, alya.png, dosen.png).
// Bila file belum ada, otomatis fallback ke inisial.

export interface Person {
  nama: string;
  peran: string;
  fotoPath: string;
  sorotan?: string;
  /** mis. "250109035 / 2025" */
  identitas?: string;
}

export const dosenPendamping: Person = {
  nama: 'Ratih Hafsarah M., S.Kom., M.Kom.',
  peran: 'Dosen Pendamping',
  fotoPath: '/team/dosen.png',
  sorotan: 'Pembimbing kegiatan riset mahasiswa (PRM) Program Riset Eksakta.',
};

export const anggotaTim: Person[] = [
  {
    nama: 'Akbar Syaputra',
    peran: 'Ketua Tim',
    fotoPath: '/team/akbar.png',
    identitas: '250109035 / 2025',
    sorotan: 'Penambahan model, tahap 6–9: ketahanan temporal, adaptasi, dan penyimpulan.',
  },
  {
    nama: 'Nafisa Raihana',
    peran: 'Anggota — Laporan akhir',
    fotoPath: '/team/nafisa.png',
    identitas: '250109053 / 2025',
    sorotan: 'Penyusunan laporan akhir.',
  },
  {
    nama: 'Alya Rosalinda',
    peran: 'Anggota — Artikel & media sosial',
    fotoPath: '/team/alya.png',
    identitas: '250309036 / 2025',
    sorotan: 'Draf artikel ilmiah dan akun media sosial.',
  },
];

export const institusi = {
  nama: 'Politeknik Negeri Cilacap',
  prodi: 'Prodi Sarjana Terapan Rekayasa Keamanan Siber',
  jurusan: 'Jurusan Komputer dan Bisnis',
  tim: 'Tim PRM-RE',
  program: 'Program Riset Mahasiswa · Bidang PRM · Riset Eksakta',
  tahun: '2026',
};