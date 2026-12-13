# language: python; file: scripts/extract_v2.py; target: Windows 10 x64
# Ekstrak nilai per butir laporan dari notebook v2 hasil eksekusi penuh
# -> out/hasil_untuk_laporan.md (angka dibaca dari output sel, bukan ketik manual).
import os, json, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # root repo
os.chdir(os.path.join(ROOT, 'notebook'))

NB = 'EuRepoC_Temporal_Robustness_Research_8model_v2.ipynb'
nb = json.load(open(NB, encoding='utf-8'))

def txt(c):
    return c['source'] if isinstance(c['source'], str) else ''.join(c['source'])

def outs(c):
    p = []
    for o in c.get('outputs', []):
        if 'text' in o:
            p.append(''.join(o['text']))
        if 'data' in o and 'text/plain' in o['data']:
            p.append(''.join(o['data']['text/plain']))
    return '\n'.join(p)

BUTIR = [
    ('T1  baseline gabungan (3 baseline)',       '=== v2 Task 1: TIGA BASELINE', 'out'),
    ('T1  model dikurangi all-ones',             '=== v2 Task 1: MACRO F1 MODEL DIKURANGI', 'out'),
    ('T2  T0_COLS global (54 kolom)',            '=== v2 Task 2: T0_COLS (global)', 'out'),
    ('T2  T0 vs T1 per split',                   '=== v2 B5: SKENARIO T0 vs T1', 'out'),
    ('T3  roster 8 model',                       'Roster utama:', 'out'),
    ('T3  assert jumlah model',                  'OK: 8 model aktif sesuai narasi', 'out'),
    ('T4a pembobotan sebelum-sesudah',           'PEMBOTAN SEBELUM vs SESUDAH', 'out'),
    ('T6  walk-forward varian sensitivitas (label eligible)', 'VARIAN SENSITIVITAS: Macro F1 atas label eligible', 'out'),
    ('T6  Wilcoxon aturan utama (>=10 pos/label)', 'WILCOXON [aturan utama', 'out'),
    ('T6  Wilcoxon sensitivitas (label eligible)', 'WILCOXON [sensitivitas', 'out'),
    ('T6  H2 memakai varian eligible', 'H2 memakai varian eligible', 'out'),
    ('T5  AUROC & PR-AUC makro',                 'AUROC & PR-AUC MAKRO PER MODEL', 'out'),
    ('T6  positif per label per lipatan',        'JUMLAH POSITIF PER LABEL PER LIPATAN', 'out'),
    ('T6  Wilcoxon aturan utama (>=10 pos/label)', 'WILCOXON [aturan utama', 'out'),
    ('T6  Wilcoxon sensitivitas (label eligible)', 'WILCOXON [sensitivitas', 'out'),
    ('T6  episodes + H1 <=2023',                 '=== H1 ROLLING-ORIGIN', 'out'),
    ('T7  ringkasan shift lintas fitur',         'RINGKASAN SHIFT LINTAS FITUR', 'out'),
    ('T7  C2ST 4 tampilan',                      'CLASSIFIER TWO-SAMPLE TEST', 'out'),
    ('T7  kurva missingness per tahun',          'MISSINGNESS PER TAHUN (%)', 'out'),
    ('T8  delta adaptasi block bootstrap',       'DELTA = RECENCY - RETRAIN', 'out'),
    ('T9  acak 30 seed vs temporal',             '30 SEED ACAK 80/20 vs TEMPORAL VAL', 'out'),
    ('T10 prevalensi populasi model',            'PREVALENSI LABEL PER PERIODE (POPULASI MODEL', 'out'),
    ('T10 missingness populasi model',           'MISSINGNESS PER PERIODE (POPULASI MODEL', 'out'),
    ('T10 jembatan pra vs model 2024',           'JEMBATAN: PREVALENSI 2024', 'out'),
    ('T11 fakta diskusi (roster)',               '=== FAKTA DISKUSI', 'out'),
    ('T12 claim registry',                       'klaim                                                                 nilai', 'out'),
    ('H2 asosiasi shift vs drop',                '=== H2: ASOSIASI SHIFT vs DROP', 'out'),
    ('B5  delta vs all-ones (tabel)',            None, 'table'),   # dari save_table
]

def find_cell(marker, kind):
    for i, c in enumerate(nb['cells']):
        hay = outs(c) if kind == 'out' else txt(c)
        if marker in hay:
            return i, hay
    return None, ''

def segment(hay, marker, cap=3500):
    """Ambil dari baris marker sampai header '===' berikutnya (atau akhir/cap)."""
    j = hay.index(marker)
    seg = hay[j:].strip()
    nxt = seg.find('\n=== ', len(marker))
    if nxt > 0:
        seg = seg[:nxt]
    for stop in ('\n[fig]', '\n<Figure'):
        k = seg.find(stop, len(marker))
        if k > 0:
            seg = seg[:k]
    if len(seg) > cap:
        seg = seg[:cap].rsplit('\n', 1)[0]
    return seg.strip()

lines = ['# Hasil v2 untuk laporan — semua angka dari eksekusi notebook (bukan ketik manual)',
         '',
         f'- Notebook: `{NB}` — **eksekusi penuh atas-ke-bawah, seed 42**',
         '- Tabel CSV: `notebook/out/tables/*.csv` · Gambar: `notebook/out/figures/`',
         '- Indeks sel = posisi 0-based dalam notebook v2 (121 sel) setelah eksekusi penuh.',
         '',
         '## Peta butir -> sel sumber',
         '',
         '| butir | sel sumber | tabel CSV |',
         '|---|---|---|']

blocks = []
seen = set()
for label, marker, kind in BUTIR:
    if marker is None:
        continue
    i, hay = find_cell(marker, kind)
    if i is None:
        lines.append(f'| {label} | TIDAK DITEMUKAN | - |')
        continue
    # tabel CSV dari save_table di window sel
    window = '\n'.join(txt(nb['cells'][k])
                       for k in range(max(0, i - 3), min(len(nb['cells']), i + 4)))
    tables = sorted(set(re.findall(r"save_table\([^,]+,\s*'([^']+)'", window)))
    tsrc = ', '.join(f'{t}.csv' for t in tables) if tables else '-'
    lines.append(f'| {label} | sel ke-{i} | {tsrc} |')
    seg = segment(hay, marker)
    if seg and seg not in seen:
        seen.add(seg)
        blocks.append((label, i, seg))

lines += ['', '---', '', '## Nilai siap salin per butir', '']
for label, i, seg in blocks:
    lines.append(f'### {label} — sel ke-{i}')
    lines.append('```')
    lines.append(seg)
    lines.append('```')
    lines.append('')

out_path = os.path.join('out', 'hasil_untuk_laporan.md')
with open(out_path, 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('written:', os.path.abspath(out_path), '| lines:', len(lines), '| blocks:', len(blocks))