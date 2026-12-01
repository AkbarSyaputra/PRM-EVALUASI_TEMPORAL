// src/pages/Sampul.tsx — halaman 1.
import { Page, FigureStat } from '../components/Frame';
import { meta } from '../data/meta';
import { institusi } from '../data/team';

export function Sampul() {
  return (
    <Page eyebrow={<>Laporan kemajuan · PRM-RE · {institusi.tahun}</>}>
      <div className="cover">
        <div>
          <h1>{meta.judul}</h1>
          <p className="dek">
            Delapan model, enam label, empat partisi waktu. Data EuRepoC v1.3.
          </p>
        </div>

        <div className="stat-row">
          <FigureStat value="3.321" caption="insiden dipakai" />
          <FigureStat value="8" caption="model dibandingkan" />
          <FigureStat value="5/9" caption="tahap selesai" />
          <FigureStat value="37,5" unit="%" caption="tahap 6 berjalan" />
        </div>

        <div className="cover-grid">
          <div>
            <div className="k">Institusi</div>
            {institusi.nama}
          </div>
          <div>
            <div className="k">Program studi</div>
            {institusi.prodi}
          </div>
          <div>
            <div className="k">Tim</div>
            {institusi.tim} · {institusi.tahun}
          </div>
          <div>
            <div className="k">Sumber data</div>
            EuRepoC v1.3 · Zenodo
          </div>
        </div>
      </div>
    </Page>
  );
}
