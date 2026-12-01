// src/format.ts — pemformatan angka gaya Indonesia.
export const MISSING = '—';

/** Format number → koma desimal Indonesia, "—" untuk null/undefined/NaN. */
export function fmt(value: number | null | undefined, digits = 3): string {
  if (value === null || value === undefined || Number.isNaN(value)) return MISSING;
  return value.toLocaleString('id-ID', {
    minimumFractionDigits: 0,
    maximumFractionDigits: digits,
  });
}

/** Jumlah desimal tetap, koma desimal Indonesia. 0.39 → "0,390" */
export function fixed(value: number | null | undefined, digits = 3): string {
  if (value === null || value === undefined || Number.isNaN(value)) return MISSING;
  return value.toFixed(digits).replace('.', ',');
}

/** Inisial dua huruf untuk fallback foto. */
export function inisial(nama: string): string {
  return nama
    .split(/[\s,.]+/)
    .filter(Boolean)
    .slice(0, 2)
    .map((w) => w[0]?.toUpperCase() ?? '')
    .join('');
}
