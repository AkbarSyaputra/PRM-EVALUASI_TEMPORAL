// src/pages/Penutup.tsx — halaman 10.
import { Page, SectionLabel, Title } from '../components/Frame';

const poin = [
  { n: '01', judul: 'Tahap 1–5 selesai', isi: 'Tahap 6 berjalan 37,5%; tahap 7–9 menunggu.' },
  {
    n: '02',
    judul: 'Sinyal awal ada, tetapi lemah',
    isi: '4 dari 8 model menang di VAL 2022, 1 di TEST 2023, 0 di FINAL 2024.',
  },
  {
    n: '03',
    judul: 'Kesimpulan bertumpu pada interval',
    isi: 'Block bootstrap dan ukuran efek; Wilcoxon hanya pelengkap.',
  },
];

export function Penutup() {
  return (
    <Page eyebrow={<>10 · Penutup</>}>
      <div>
        <Title>Informasi awal berguna, batasnya jelas</Title>
      </div>

      <ol className="rows">
        {poin.map((p) => (
          <li className="row" key={p.n}>
            <span className="n">{p.n}</span>
            <div>
              <h4>{p.judul}</h4>
              <p>{p.isi}</p>
            </div>
          </li>
        ))}
      </ol>

      <div>
        <SectionLabel>Pesan penutup</SectionLabel>
        <p className="lead-in">
          Model dapat memakai informasi awal, tetapi marginnya tipis dan mengecil seiring waktu —
          sejalan dengan pergeseran label dan naiknya kekosongan data.
        </p>
      </div>

      <p className="note">
        Seed 42. Data 2024 berlabel eksploratif. Dataset EuRepoC v1.3 dari Zenodo.
      </p>
    </Page>
  );
}
