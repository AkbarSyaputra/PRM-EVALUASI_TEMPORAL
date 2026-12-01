// src/pages/Solusi.tsx — halaman 8: masalah → solusi.
import { Page, Title } from '../components/Frame';
import { solusiList } from '../data/solusi';

const hitung = (st: string) => solusiList.filter((s) => s.status === st).length;

export function Solusi() {
  return (
    <Page
      eyebrow={<>08 · Solusi</>}
      run={`${hitung('selesai')} selesai · ${hitung('berjalan')} berjalan · ${hitung('rencana')} rencana`}
    >
      <div>
        <Title>Setiap kendala sudah punya penawar</Title>
      </div>

      <ol className="rows">
        {solusiList.map((s) => (
          <li className="row" key={s.no}>
            <span className="n">{String(s.no).padStart(2, '0')}</span>
            <div>
              <h4>{s.masalah}</h4>
              <p>
                <span
                  className={`dot ${s.status === 'selesai' ? 'done' : s.status === 'berjalan' ? 'running' : 'pending'}`}
                />
                {s.solusi}
              </p>
            </div>
          </li>
        ))}
      </ol>

      <p className="note">
        Titik hijau = selesai, kuning = berjalan, abu = rencana. Adaptasi menunggu tahap 7.
      </p>
    </Page>
  );
}
