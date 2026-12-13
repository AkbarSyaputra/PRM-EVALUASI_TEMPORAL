import asyncio, time, nbformat, os

def _log(msg):
    with open('_appendix_run.log','a',encoding='utf-8') as f:
        f.write(f'{time.strftime("%H:%M:%S")} {msg}\n')
from nbclient import NotebookClient

NB = 'EuRepoC_Appendix_Modul_BCD.ipynb'

async def main():
    nb = nbformat.read(NB, as_version=4)
    client = NotebookClient(
        nb, timeout=7200, kernel_name='python3',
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
                print(f'[{time.time()-t0:6.0f}s] cell {i} ERROR: {errs[0]["ename"]} {str(errs[0]["evalue"])[:200]}', flush=True); _log(f'cell {i} ERROR: {errs[0]["ename"]} {str(errs[0]["evalue"])[:200]}')
                nbformat.write(nb, NB)
                print('RUN STOPPED AT ERROR', flush=True)
                raise SystemExit(1)
            print(f'[{time.time()-t0:6.0f}s] cell {i} ok', flush=True); _log(f'cell {i} ok')
            nbformat.write(nb, NB)
    print('ALL CELLS EXECUTED OK', flush=True); _log('ALL CELLS EXECUTED OK')

asyncio.run(main())
