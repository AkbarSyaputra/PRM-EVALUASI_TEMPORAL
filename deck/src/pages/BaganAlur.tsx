// src/pages/BaganAlur.tsx — halaman 3: alur 11 tahap, dua versi.
import { useState } from 'react';
import { Page, SectionLabel, Title } from '../components/Frame';
import { flowStages } from '../data/flow';

const statusText = { done: 'selesai', running: 'berjalan', pending: 'belum' } as const;

export function BaganAlur() {
  const [aktif, setAktif] = useState(flowStages[0].id);
  const s = flowStages.find((x) => x.id === aktif) ?? flowStages[0];
  const totalBaru = flowStages.reduce((n, x) => n + x.metodeBaru.length, 0);

  return (
    <Page eyebrow={<>03 · Alur</>} run={`${flowStages.length} tahap · ${totalBaru} metode baru`}>
      <div>
        <Title>Sebelas tahap, enam menjadi delapan model</Title>
      </div>

      <div className="split a">
        <ol className="rail" aria-label="Tahap penelitian">
          {flowStages.map((st) => (
            <li key={st.id}>
              <button type="button" aria-current={st.id === aktif} onClick={() => setAktif(st.id)}>
                <span className="code">{st.kode}</span>
                <span className="nm">{st.nama}</span>
                <span className="tag">
                  <span className={`dot ${st.status}`} />
                  {st.metodeBaru.length > 0 ? `+${st.metodeBaru.length}` : statusText[st.status]}
                </span>
              </button>
            </li>
          ))}
        </ol>

        <div className="detail" aria-live="polite">
          <h3>
            {s.kode} — {s.nama}
          </h3>
          <p className="meta">{statusText[s.status]}</p>
          <p>{s.ringkasan.split('. ')[0]}</p>

          {s.metodeBaru.length > 0 && (
            <>
              <SectionLabel>Ditambahkan di v2</SectionLabel>
              <ul className="methods">
                {s.metodeBaru.map((m) => (
                  <li className="new" key={m.id}>
                    <b>{m.label.replace('⭐ ', '')}</b>
                  </li>
                ))}
              </ul>
            </>
          )}

          <p className="note" style={{ marginTop: 12 }}>
            Klik tahap di kiri. Versi awal: enam model. Versi terbaru: delapan model.
          </p>
        </div>
      </div>
    </Page>
  );
}
