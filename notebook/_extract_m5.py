# language: python, file: _extract_m5.py, runtime: Python 3.11, platform: Windows x64
# Pasca-run M56789: verifikasi sel 78/81 tereksekusi, ekstrak output M5,
# dan sediakan nilai bootstrap berpasangan baru untuk sinkron md 129.
import json

nb = json.load(open('EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb', encoding='utf-8'))
cells = nb['cells']

def out(i):
    s = ''
    for o in cells[i].get('outputs', []):
        t = o.get('text', [])
        s += ''.join(t) if isinstance(t, list) else (t or '')
    return s

errs = [i for i, c in enumerate(cells) if c['cell_type'] == 'code'
        and any(o.get('output_type') == 'error' for o in c.get('outputs', []))]
execd = sum(1 for c in cells if c['cell_type'] == 'code' and c.get('execution_count'))
print(f'cells={len(cells)} executed={execd} errors={errs}')

print('\n===== M5 OUTPUT (sel 78) =====')
print(out(78))
