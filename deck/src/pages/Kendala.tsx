// src/pages/Kendala.tsx — halaman 5: kendala metode tahap 6.
import { Page, SectionLabel, Title, FigureStat } from '../components/Frame';
import { kendalaRingkas, kendalaLain } from '../data/kendala';

export function Kendala() {
  return (
    <Page eyebrow={<>05 · Kendala</>} run={`capaian ${kendalaRingkas.capaian}`}>
      <div>
        <Title>Uji yang dirancang tidak bisa menyimpulkan apa pun</Title>
      </div>

      <div className="stat-row">
        <FigureStat value="0,25" caption="p minimum · 3 periode" />
        <FigureStat value="0,0625" caption="p minimum · 5 model" />
        <FigureStat value="2/13" caption="lipatan lolos aturan" />
        <FigureStat value="0,5" caption="p minimum · walk-forward" />
      </div>

      <div className="split b">
        <div>
          <SectionLabel>Mengapa buntu</SectionLabel>
          <p className="lead-in">
            Wilcoxon dua sisi eksak tidak bisa turun di bawah 2/2ⁿ. Tiga periode memberi 0,25; lima
            model memberi 0,0625. Ambang 0,05 mustahil, sebesar apa pun efeknya.
          </p>
          <p className="lead-in" style={{ marginTop: 10 }}>
            Model dan periode juga bukan unit replikasi independen — rancangan itu pseudo-replication.
          </p>
        </div>

        <div>
          <SectionLabel>Kendala lain</SectionLabel>
          <ol className="rows">
            {kendalaLain.map((k, i) => (
              <li className="row" key={k.judul}>
                <span className="n">{String(i + 1).padStart(2, '0')}</span>
                <div>
                  <h4>{k.judul}</h4>
                  <p>{k.isi}</p>
                </div>
              </li>
            ))}
          </ol>
        </div>
      </div>

      <div>
        <SectionLabel>Penyesuaian</SectionLabel>
        <p className="lead-in">
          Unit inferensi pindah ke insiden dalam blok waktu; interval dari block bootstrap; Wilcoxon
          turun menjadi pelengkap deskriptif.
        </p>
      </div>
    </Page>
  );
}
