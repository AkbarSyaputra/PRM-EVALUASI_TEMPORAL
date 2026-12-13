// src/data/models.ts — perbandingan 6 model lama vs 8 model baru.
// Sumber: notebook/archive/hasil_untuk_laporan_v2_2026-12-01.md (sel 52, 48) + laporan Tabel 4.2.
// Angka diverifikasi identik dengan output v3_executed (run 2026-12-09).
// Angka memakai koma desimal Indonesia; nilai tersimpan sebagai number murni.

export interface ModelRow {
  /** Nama pada notebook */
  kode: string;
  /** Nama tampilan */
  nama: string;
  /** Model ini termasuk roster lama (6 model)? */
  lama: boolean;
  macroF1: {
    val2022: number;
    test2023: number;
    final2024: number;
  };
  deltaAllOnes: {
    val2022: number;
    test2023: number;
    final2024: number;
  };
}

/** Roster 8 model (skenario T1), angka persis dari notebook v2 seed 42. */
export const models: ModelRow[] = [
  {
    kode: 'LogReg_OVR',
    nama: 'Logistic Regression (OvR)',
    lama: true,
    macroF1: { val2022: 0.5192, test2023: 0.4943, final2024: 0.4227 },
    deltaAllOnes: { val2022: 0.1097, test2023: 0.0141, final2024: -0.0454 },
  },
  {
    kode: 'RandomForest',
    nama: 'Random Forest',
    lama: true,
    macroF1: { val2022: 0.4147, test2023: 0.4322, final2024: 0.3971 },
    deltaAllOnes: { val2022: 0.0053, test2023: -0.048, final2024: -0.071 },
  },
  {
    kode: 'ExtraTrees',
    nama: 'Extra Trees',
    lama: true,
    macroF1: { val2022: 0.3383, test2023: 0.363, final2024: 0.3421 },
    deltaAllOnes: { val2022: -0.0711, test2023: -0.1172, final2024: -0.126 },
  },
  {
    kode: 'HistGB',
    nama: 'HistGradientBoosting',
    lama: true,
    macroF1: { val2022: 0.3904, test2023: 0.4221, final2024: 0.3612 },
    deltaAllOnes: { val2022: -0.019, test2023: -0.0581, final2024: -0.107 },
  },
  {
    kode: 'XGBoost',
    nama: 'XGBoost',
    lama: true,
    macroF1: { val2022: 0.4375, test2023: 0.4576, final2024: 0.4022 },
    deltaAllOnes: { val2022: 0.0281, test2023: -0.0226, final2024: -0.0659 },
  },
  {
    kode: 'LightGBM',
    nama: 'LightGBM',
    lama: true,
    macroF1: { val2022: 0.4383, test2023: 0.469, final2024: 0.3924 },
    deltaAllOnes: { val2022: 0.0289, test2023: -0.0112, final2024: -0.0757 },
  },
  {
    kode: 'CatBoost',
    nama: 'CatBoost',
    lama: false,
    macroF1: { val2022: 0.3914, test2023: 0.4247, final2024: 0.425 },
    deltaAllOnes: { val2022: -0.018, test2023: -0.0555, final2024: -0.0431 },
  },
  {
    kode: 'LinearSVM',
    nama: 'Linear SVM (terkalibrasi)',
    lama: false,
    macroF1: { val2022: 0.2709, test2023: 0.2737, final2024: 0.2434 },
    deltaAllOnes: { val2022: -0.1385, test2023: -0.2065, final2024: -0.2247 },
  },
];
