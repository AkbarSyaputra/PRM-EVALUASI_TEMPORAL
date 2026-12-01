// src/pages/Rencana.tsx — halaman 9: jadwal minggu 1–6.
import { Page, SectionLabel, Title } from '../components/Frame';
import { rencanaKegiatan, mingguKerja } from '../data/rencana';
import { luaran } from '../data/penutup';
import { fmt } from '../format';

/** "Minggu 2–5" → [1, 2, 3, 4]; "Minggu 4" → [3]. */
function mingguDari(waktu: string): number[] {
  const angka = waktu.match(/\d+/g)?.map(Number) ?? [];
  if (angka.length === 0) return [];
  const awal = angka[0];
  const akhir = angka.length > 1 ? angka[1] : awal;
  return Array.from({ length: Math.max(akhir - awal + 1, 0) }, (_, i) => awal - 1 + i);
}

export function Rencana() {
  return (
    <Page eyebrow={<>09 · Rencana</>} run="5 minggu kerja · 1 cadangan">
      <div>
        <Title>Lima minggu kerja, satu untuk memeriksa angka</Title>
      </div>

      <div className="split c">
        <div>
          <SectionLabel>Tabel 6.1</SectionLabel>
          <table className="gantt">
            <thead>
              <tr>
                <th>Kegiatan</th>
                {mingguKerja.map((m) => (
                  <th key={m.minggu} style={{ width: `${60 / mingguKerja.length}%` }}>
                    {m.minggu.replace('Minggu ', 'M')}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {rencanaKegiatan.map((k) => {
                const aktif = mingguDari(k.waktu);
                return (
                  <tr key={k.no}>
                    <td>
                      {k.nama}
                      <span className="dim" style={{ display: 'block', fontSize: 10.5 }}>
                        {k.penanggungJawab}
                      </span>
                    </td>
                    {mingguKerja.map((_, i) => (
                      <td className="w" key={i}>
                        <div className={`cell ${aktif.includes(i) ? 'on' : ''}`} />
                      </td>
                    ))}
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        <div>
          <SectionLabel>Luaran</SectionLabel>
          <ul className="methods">
            {luaran.map((l) => (
              <li key={l.jenis}>
                <b>{fmt(l.capaian, 0)}%</b> — {l.jenis}
              </li>
            ))}
          </ul>
          <SectionLabel>Kalender</SectionLabel>
          <p className="note">
            Bila mulai 30 November 2026: 30 Nov–6 Des, 7–13, 14–20, 21–27 Des, 28 Des–3 Jan,
            cadangan 4–10 Jan.
          </p>
          <p className="note" style={{ marginTop: 10 }}>
            Cut-off EuRepoC v1.3 belum tercatat.
          </p>
        </div>
      </div>
    </Page>
  );
}
