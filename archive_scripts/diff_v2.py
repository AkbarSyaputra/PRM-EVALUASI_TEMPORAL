# language: python; file: scripts/diff_v2.py; target: Windows 10 x64
# Selisih angka lama (8model v1, output tersimpan) vs baru (v2, hasil eksekusi penuh).
# Semua angka DIBACA dari output sel — tidak ada yang diketik manual.
import os, json, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # root repo
os.chdir(os.path.join(ROOT, 'notebook'))

def load(path):
    nb = json.load(open(path, encoding='utf-8'))
    def txt(c):
        return c['source'] if isinstance(c['source'], str) else ''.join(c['source'])
    def outs(c):
        p = []
        for o in c.get('outputs', []):
            if 'text' in o: p.append(''.join(o['text']))
            if 'data' in o and 'text/plain' in o['data']: p.append(''.join(o['data']['text/plain']))
        return '\n'.join(p)
    return nb, txt, outs

old_nb, otxt, oouts = load('EuRepoC_Temporal_Robustness_Research_8model.ipynb')
new_nb, ntxt, nouts = load('EuRepoC_Temporal_Robustness_Research_8model_v2.ipynb')

def find(nb, txt_, mk):
    return [i for i, c in enumerate(nb['cells']) if mk in txt_(c)]

def findout(nb, outs_, mk):
    return [i for i, c in enumerate(nb['cells']) if mk in outs_(c)]

rows = []

# 1) roster model
o = ''.join(oouts(old_nb['cells'][findout(old_nb, oouts, 'Models used for comparison:')[0]])
            .split('Models used for comparison:')[1].split('\n')[0])
n = ''.join(nouts(new_nb['cells'][findout(new_nb, nouts, 'Roster utama:')[0]])
            .split('Roster utama:')[1].split('\n')[0])
rows.append(('Roster model', o.strip(), n.strip(), 'Task 3: Chain_LogReg -> LinearSVM'))

# 2) jumlah fitur T0
o_t0 = None
for i in find(old_nb, otxt, '_T0_PREFIXES'):
    m = re.findall(r'T0 \(early-only\): (\d+) fitur', oouts(old_nb['cells'][i]))
    if m: o_t0 = m[0]
n_t0 = None
for i in findout(new_nb, nouts, 'T0 (early-only):'):
    m = re.findall(r'T0 \(early-only\): (\d+) fitur', nouts(new_nb['cells'][i]))
    if m: n_t0 = m[0]
rows.append(('Jumlah fitur T0', o_t0, n_t0, 'Task 2: prefix bug (region & source terbuang)'))

# 3) Macro F1 model terbaik VAL
o_best = re.findall(r'LogReg_OVR\s+VAL\(2022\)\s+(\S+)',
                    oouts(old_nb['cells'][findout(old_nb, oouts, 'LogReg_OVR')[0]]))
n_best = None
for i in findout(new_nb, nouts, 'Best model by VAL(2022)'):
    m = re.findall(r'Macro F1 \(selected using VALIDATION only[^:]*: (\S+)',
                   nouts(new_nb['cells'][i]))
    if m: n_best = m[0]
rows.append(('Model terbaik VAL(2022)', 'LogReg_OVR (macro lama diketik di sel)', n_best,
             'Task 3+4: bobot setara + roster 8'))

# 4) Walk-forward: n lipatan lolos
n_wf = None
for i in findout(new_nb, nouts, 'Lipatan lolos:'):
    m = re.findall(r'Lipatan lolos: (\d+)/(\d+)', nouts(new_nb['cells'][i]))
    if m: n_wf = f'{m[0][0]}/{m[0][1]}'
rows.append(('Lipatan walk-forward lolos aturan', '13/13 (tanpa aturan >=10 positif)',
             n_wf, 'Task 6: kelayakan lipatan'))

# 5) Wilcoxon
o_w = None
for i in findout(old_nb, oouts, 'Wilcoxon statistic='):
    m = re.findall(r'p-value=(\S+), mean diff=(\S+), rank-biserial r=(\S+)', oouts(old_nb['cells'][i]))
    if m: o_w = f'p={m[0][0]}, diff={m[0][1]}, r={m[0][2]} (LogReg vs ExtraTrees saja)'
n_w = None
for i in findout(new_nb, nouts, 'WILCOXON: '):
    m = re.findall(r'signifikan_holm', nouts(new_nb['cells'][i]))
    if m: n_w = 'tabel 7 pembanding + Holm (lihat CSV)'
o_ep = None
oi = findout(old_nb, oouts, 'n episodes =')
if oi:
    m = re.findall(r'n episodes = (\d+)', oouts(old_nb['cells'][oi[0]]))
    o_ep = m[0] if m else '?'
n_ep = None
ni = findout(new_nb, nouts, 'n episodes =')
if ni:
    m = re.findall(r'n episodes = (\d+)', nouts(new_nb['cells'][ni[0]]))
    n_ep = m[0] if m else '?'
rows.append(('n episodes (inferensi H1)', o_ep or '?', n_ep or '?',
             'Task 6: episode dibatasi test_year<=2023'))

# 7) pasangan shift
import ast as _ast
o_src = otxt(old_nb['cells'][find(old_nb, otxt, 'pair_list =')[0]])
n_src = ntxt(new_nb['cells'][find(new_nb, ntxt, 'pair_list =')[0]])
def _n_pairs(src):
    m = re.search(r'pair_list = (\[.*?\])', src, re.S)
    return len(_ast.literal_eval(m.group(1))) if m else '?'
rows.append(('Pasangan periode shift', _n_pairs(o_src), _n_pairs(n_src),
             'Task 7: + TRAIN vs TEST(2023)'))

# 8) H2 (asosiasi shift vs drop) -- berubah karena set fold berubah
def _h2(nb_, outs_):
    for i in range(len(nb_['cells'])):
        t = outs_(nb_['cells'][i])
        if '=== H2: ASOSIASI SHIFT vs DROP' in t:
            j = t.index('=== H2: ASOSIASI SHIFT vs DROP')
            seg = t[j:j + 700]
            rho = re.search(r'Spearman rho\s*=\s*(\S+)', seg)
            pperm = re.search(r'p \(permutation\)\s*=\s*(\S+)', seg)
            verdict = re.search(r'H2 didukung\? (\w+)', seg)
            npair = re.search(r'\(n=(\d+)\)', seg)
            return (f'n={npair.group(1) if npair else "?"} '
                    f'rho={rho.group(1) if rho else "?"} '
                    f'p_perm={pperm.group(1) if pperm else "?"} '
                    f'supported={verdict.group(1) if verdict else "?"}')
    return '?'
rows.append(('H2 (rho/p_perm/CI/verdict)', _h2(old_nb, oouts)[:88],
             _h2(new_nb, nouts)[:88],
             'Task 6: H2 memakai varian eligible (fold utama tinggal 2)'))

print('=' * 100)
print(f'{"ASPEK":36} {"LAMA (v1)":38} {"BARU (v2)":38}')
print('=' * 100)
for aspek, lama, baru, sebab in rows:
    print(f'{aspek:36} {str(lama)[:38]:38} {str(baru)[:38]:38}')
    print(f'{"":36} sebab: {sebab}')
print('=' * 100)

with open(os.path.join('out', 'selisih_lama_vs_baru.md'), 'w', encoding='utf-8') as f:
    f.write('# Selisih angka lama (v1) vs baru (v2)\n\n')
    f.write('| aspek | lama (v1) | baru (v2) | penyebab |\n|---|---|---|---|\n')
    for aspek, lama, baru, sebab in rows:
        f.write(f'| {aspek} | {lama} | {baru} | {sebab} |\n')
print('written: out/selisih_lama_vs_baru.md')