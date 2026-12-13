# language: python; file: scripts/exec_v2.py; target: Windows 10 x64
# Jalankan semua sel notebook v2 dari atas ke bawah dengan nbclient.
# Gagal di sel mana pun -> notebook TIDAK disimpan (output lama tetap utuh) dan
# sel + traceback dicetak ke log.
import os, sys, time, traceback
import nbformat
from nbclient import NotebookClient

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # root repo
os.chdir(os.path.join(ROOT, 'notebook'))   # kandidat CSV & out/ relatif ke notebook/

NB = 'EuRepoC_Temporal_Robustness_Research_8model_v2.ipynb'
LOG = 'exec_v2.log'

nb = nbformat.read(NB, as_version=4)
client = NotebookClient(nb, timeout=900, kernel_name='python3',
                        allow_errors=False, record_timing=True)
t0 = time.time()
try:
    client.execute()
except Exception:
    # identifikasi sel gagal dari state notebook
    with open(LOG, 'w', encoding='utf-8') as f:
        f.write(traceback.format_exc())
        for i, c in enumerate(nb.cells):
            if c.cell_type == 'code':
                for o in c.get('outputs', []):
                    if o.get('output_type') == 'error':
                        f.write(f'\n=== FAILED cell #{i} (ename={o.get("ename")}) ===\n')
                        f.write(''.join(o.get('traceback', []))[-4000:])
                        src = c.source if isinstance(c.source, str) else ''.join(c.source)
                        f.write(f'\n--- source head ---\n{src[:800]}\n')
    print('EXEC FAILED; see', LOG)
    sys.exit(1)

nbformat.write(nb, NB)
with open(LOG, 'w', encoding='utf-8') as f:
    f.write(f'EXEC OK in {time.time()-t0:.0f}s\n')
print(f'EXEC OK in {time.time()-t0:.0f}s -> {NB}')