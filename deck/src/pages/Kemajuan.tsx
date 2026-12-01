// src/pages/Kemajuan.tsx — halaman 4: capaian sembilan tahap.
import { Page, SectionLabel, Title, FigureStat } from '../components/Frame';
import { stages, rataRata } from '../data/stages';
import { fmt } from '../format';

const RINGKAS: Record<number, string> = {
  1: 'Pemeriksaan data',
  2: 'Prapemrosesan',
  3: 'Pembagian temporal',
  4: 'Model',
  5: 'Pergeseran',
  6: 'Ketahanan temporal',
  7: 'Strategi adaptasi',
  8: 'Stabilitas',
  9: 'Pengujian akhir',
};

export function Kemajuan() {
  const maks = Math.max(...stages.map((s) => s.capaian));
  const selesai = stages.filter((s) => s.status === 'done').length;
  const berjalan = stages.filter((s) => s.status === 'running').length;
  const belum = stages.filter((s) => s.status === 'pending').length;

  return (
    <Page eyebrow={<>04 · Capaian</>} run={`rata-rata ${rataRata.tabel41}%`}>
      <div>
        <Title>Lima tahap selesai, empat masih terbuka</Title>
      </div>

      <div className="stat-row">
        <FigureStat value={String(selesai)} caption="tahap selesai" />
        <FigureStat value={String(berjalan)} caption="tahap berjalan" />
        <FigureStat value={String(belum)} caption="tahap belum" />
        <FigureStat value="6/16" caption="evaluasi tahap 6" />
      </div>

      <div className="barlist tall">
        {stages.map((s) => (
          <div className="barlist-row" key={s.no}>
            <span className="barlist-name">
              <span className="num dim">{s.no}</span> {RINGKAS[s.no] ?? s.nama}
            </span>
            <span className="barlist-track">
              <span
                className={`barlist-fill ${s.status === 'running' ? 'warn' : s.status === 'pending' ? 'muted' : ''}`}
                style={{ width: `${(s.capaian / maks) * 100}%` }}
              />
            </span>
            <span className="barlist-val">{fmt(s.capaian, 1)}%</span>
          </div>
        ))}
      </div>

      <div className="split b">
        <div>
          <SectionLabel>Yang tersisa</SectionLabel>
          <ul className="methods">
            <li>Dua skema evaluasi: TEST 2023 dan walk-forward</li>
            <li>Sepuluh evaluasi belum jalan</li>
            <li>Analisis perubahan distribusi: tiga periode</li>
          </ul>
        </div>
        <div>
          <SectionLabel>Populasi</SectionLabel>
          <ul className="methods">
            <li>3.414 baris, 93 dibuang → 3.321 insiden</li>
            <li>84 kolom T1, 54 kolom T0</li>
            <li>Enam label multilabel</li>
          </ul>
        </div>
      </div>
    </Page>
  );
}
