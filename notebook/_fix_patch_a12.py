"""Perbaikan kecil pasca-patch: string literal C4 (sel 64) + pembersihan
sisipan yang salah tempat di sel 26.3 (leakage) akibat edit numerik.
"""
import json

NB = 'EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb'

with open(NB, encoding='utf-8') as f:
    nb = json.load(f)
cells = nb['cells']


def src(i):
    s = cells[i]['source']
    return ''.join(s) if isinstance(s, list) else s


def set_src(i, new):
    cells[i]['source'] = new.splitlines(True)


fixed = []

# --- sel 64: perbaiki string literal rusak + hapus baris sisa ---
s = src(64)
old = ("print('Perbandingan label antar versi 1.0-1.2 TIDAK dapat dijalankan: versi lama tidak \"\n"
       "      'tersedia lokal (hanya 1.3); batasan ini dicatat di narasi (Limitations).')\n")
new = ("print('Perbandingan label antar versi 1.0-1.2 TIDAK dapat dijalankan: versi lama tidak '\n"
       "      'tersedia lokal (hanya 1.3); batasan ini dicatat di narasi (Limitations).')\n")
assert s.count(old) == 1, 'C4 string tidak ditemukan'
s = s.replace(old, new)

old2 = 'changed.append("A12 C4 offline")\n'
assert s.count(old2) == 1, 'changed.append tidak ditemukan'
s = s.replace(old2, '# A12 selesai: audit versi dataset offline\n')
set_src(64, s)
fixed.append('cell 64 C4 string + leftover')

# --- sel 26.3: hapus 2 baris asing yang tersisip salah tempat ---
for i, c in enumerate(cells):
    s = src(i)
    if '# 26.3 -- LEAKAGE KELOMPOK' in s:
        lines = s.splitlines(True)
        out = []
        for ln in lines:
            if ("print('Perbandingan label antar versi" in ln
                    or '# A12 selesai: audit versi dataset offline' in ln):
                continue
            out.append(ln)
        set_src(i, ''.join(out))
        fixed.append(f'cell {i} cleanup')
        break

with open(NB, 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('FIX OK:', fixed)
