import asyncio, time, nbformat

def _save(nb, path, tries=8):
    import os
    for _ in range(tries):
        try:
            nbformat.write(nb, path)
            return
        except OSError:
            time.sleep(1.5)
    raise OSError(f'gagal menulis {path} setelah {tries} percobaan')
from nbclient import NotebookClient

import os
NB = os.path.abspath('EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb')

async def main():
    nb = nbformat.read(NB, as_version=4)
    client = NotebookClient(
        nb, timeout=3600, kernel_name='python3',
        resources={'metadata': {'path': '.'}},
    )
    t0 = time.time()
    async with client.async_setup_kernel():
        for i, cell in enumerate(nb.cells):
            if cell.cell_type != 'code':
                continue
            await client.async_execute_cell(cell, i)
            errs = [o for o in cell.outputs if o.get('output_type') == 'error']
            if errs:
                print(f'[{time.time()-t0:6.0f}s] cell {i} ERROR: {errs[0]["ename"]} {str(errs[0]["evalue"])[:200]}', flush=True)
                _save(nb, NB)
                print('RUN STOPPED AT ERROR', flush=True)
                raise SystemExit(1)
            print(f'[{time.time()-t0:6.0f}s] cell {i} ok', flush=True)
            _save(nb, NB)
    print('ALL CELLS EXECUTED OK', flush=True)

asyncio.run(main())
