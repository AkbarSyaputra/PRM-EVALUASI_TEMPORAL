// src/data/penting.ts — grafik & kartu ringkas halaman "Data Penting".
// Sumber asli: notebook/archive/hasil_untuk_laporan_v2_2026-12-01.md + Tabel 4.3 laporan
// (diarsipkan 2026-12-13; run otoritas = notebook v3_executed).

/** Prevalensi label per periode, % (sel 43, populasi model 3.321 insiden). */
export interface PrevalensiRow {
  label: string;
  train: number;
  val2022: number;
  test2023: number;
  final2024: number;
}

export const prevalensiLabel: PrevalensiRow[] = [
  { label: 'Data theft', train: 43.6, val2022: 29.7, test2023: 30.8, final2024: 30.8 },
  { label: 'Data theft & Doxing', train: 12.8, val2022: 16.4, test2023: 12.2, final2024: 8.4 },
  { label: 'Disruption', train: 39.2, val2022: 37.6, test2023: 53.1, final2024: 48.6 },
  { label: 'Hijacking with Misuse', train: 33.9, val2022: 48.6, test2023: 72.2, final2024: 74.4 },
  { label: 'Hijacking without Misuse', train: 7.2, val2022: 20.6, test2023: 11.3, final2024: 10.9 },
  { label: 'Ransomware', train: 1.6, val2022: 9.6, test2023: 29.6, final2024: 31.5 },
];

/** Kekosongan data fitur kunci per periode, % (Tabel 4.3 / sel 43). */
export interface MissingnessRow {
  periode: string;
  n: number;
  cyberConflictIssue: number;
  offlineConflictIssue: number;
  initiatorCategory: number;
  mitreInitialAccess: number;
  zeroDays: number;
  sourceDisclosure: number;
}

export const missingness: MissingnessRow[] = [
  { periode: 'TRAIN (≤2021)', n: 1545, cyberConflictIssue: 33.1, offlineConflictIssue: 66.7, initiatorCategory: 18.0, mitreInitialAccess: 94.5, zeroDays: 0.8, sourceDisclosure: 0.3 },
  { periode: 'VALIDATION (2022)', n: 354, cyberConflictIssue: 40.1, offlineConflictIssue: 49.4, initiatorCategory: 27.7, mitreInitialAccess: 63.0, zeroDays: 3.1, sourceDisclosure: 2.0 },
  { periode: 'TEST (2023)', n: 723, cyberConflictIssue: 72.6, offlineConflictIssue: 79.3, initiatorCategory: 47.0, mitreInitialAccess: 78.6, zeroDays: 1.8, sourceDisclosure: 1.7 },
  { periode: 'FINAL (2024)*', n: 699, cyberConflictIssue: 82.5, offlineConflictIssue: 85.8, initiatorCategory: 58.9, mitreInitialAccess: 86.1, zeroDays: 14.0, sourceDisclosure: 5.6 },
];

export const missingnessFitur = [
  { key: 'cyberConflictIssue', label: 'cyber_conflict_issue' },
  { key: 'offlineConflictIssue', label: 'offline_conflict_issue' },
  { key: 'initiatorCategory', label: 'initiator_category' },
  { key: 'mitreInitialAccess', label: 'mitre_initial_access' },
  { key: 'zeroDays', label: 'zero_days' },
  { key: 'sourceDisclosure', label: 'source_disclosure' },
] as const;

/** Pergeseran distribusi: JSD & PSI lintas fitur mentah, rata-rata per pasangan (sel 64). */
export interface ShiftRow {
  pasangan: string;
  jsdRata: number;
  psiRata: number;
  fiturTeratas: string;
}

export const shift: ShiftRow[] = [
  {
    pasangan: 'TRAIN (≤2021) → VAL (2022)',
    jsdRata: 0.0236,
    psiRata: 0.1445,
    fiturTeratas: 'incident_type=0,1422 · offline_conflict_level=0,1362 · mitre_initial_access=0,1227',
  },
  {
    pasangan: 'VAL (2022) → TEST (2023)',
    jsdRata: 0.0191,
    psiRata: 0.1157,
    fiturTeratas: 'incident_type=0,1381 · offline_conflict_level=0,0929 · initiator_category=0,0713',
  },
  {
    pasangan: 'TRAIN (≤2021) → TEST (2023)',
    jsdRata: 0.0333,
    psiRata: 0.2246,
    fiturTeratas: 'incident_type=0,3321 · initiator_category=0,1601 · offline_conflict_level=0,1304',
  },
  {
    pasangan: 'TEST (2023) → FINAL (2024)*',
    jsdRata: 0.0057,
    psiRata: 0.0346,
    fiturTeratas: 'zero_days_p=0,0484 · incident_type=0,0299 · source_disclosure=0,0228',
  },
  {
    pasangan: 'TRAIN (≤2021) → FINAL (2024)*',
    jsdRata: 0.0392,
    psiRata: 0.2621,
    fiturTeratas: 'incident_type=0,3351 · initiator_category=0,2277 · source_disclosure=0,1754',
  },
];

/** C2ST: AUC per pasangan & tampilan (sel 64). AUC ≈ 0,5 = shift tak terdeteksi. */
export interface C2stRow {
  pasangan: string;
  view: string;
  auc: number;
  terdeteksi: boolean;
}

/** Skenario fitur T0 vs T1, Macro F1 LogReg terbaik per split (sel 52). */
export const skenarioT = {
  t0Kolom: 54,
  t1Kolom: 84,
  t0Mentah: 4,
  t1Mentah: 10,
  perSplit: [
    { split: 'VAL 2022', t0: 0.4845, t1: 0.5192, eksploratif: false },
    { split: 'TEST 2023', t0: 0.432, t1: 0.4943, eksploratif: false },
    { split: 'FINAL 2024*', t0: 0.4053, t1: 0.4227, eksploratif: true },
  ],
  catatan:
    'T0 = angka utama klaim klasifikasi dini (hanya fitur awal); T1 = batas atas (fitur awal + fitur meragukan).',
} as const;

/** Pembagian acak vs temporal (sel 58). */
export const acakVsTemporal = {
  acak: { metode: 'acak 80/20 (30 seed, LogReg)', n: 30, macroF1: 0.5818, ciLo: 0.5649, ciHi: 0.599 },
  temporal: { metode: 'temporal VAL (2022), LogReg_OVR', n: 354, macroF1: 0.5192, ciLo: 0.4895, ciHi: 0.5461 },
  selisih: 0.0627,
  catatan:
    'Split acak mencakup semua tahun (termasuk 2023 dan 2024) di fold ujinya → kebocoran waktu; skor acak bukan estimasi generalisasi temporal, hanya penanda besarnya keuntungan yang diberi pembagian acak.',
} as const;

/** Partisi temporal (laporan 3.1). */
export const partisi = [
  { nama: 'TRAIN', periode: '≤ 2021', n: 1545 },
  { nama: 'VALIDATION', periode: '2022', n: 354 },
  { nama: 'TEST', periode: '2023', n: 723 },
  { nama: 'FINAL TEST', periode: '2024*', n: 699 },
] as const;