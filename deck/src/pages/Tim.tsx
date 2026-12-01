// src/pages/Tim.tsx — halaman 2: tim dan dosen pendamping.
import { useState } from 'react';
import { Page, SectionLabel, Title } from '../components/Frame';
import { anggotaTim, dosenPendamping, institusi } from '../data/team';
import { inisial } from '../format';

function Portrait({ nama, src }: { nama: string; src: string }) {
  const [gagal, setGagal] = useState(false);
  if (gagal) {
    return (
      <span className="portrait" aria-hidden>
        {inisial(nama)}
      </span>
    );
  }
  return (
    <img className="portrait" src={src} alt={nama} onError={() => setGagal(true)} />
  );
}

export function Tim() {
  return (
    <Page eyebrow={<>02 · Tim</>}>
      <div>
        <Title>Empat orang, satu pembagian kerja</Title>
      </div>

      <div className="split a">
        <ul className="people">
          {anggotaTim.map((p) => (
            <li className="person" key={p.nama}>
              <Portrait nama={p.nama} src={p.fotoPath} />
              <div>
                <p className="name">{p.nama}</p>
                <p className="role">{p.peran}</p>
                {p.identitas && <p className="id">{p.identitas}</p>}
              </div>
              <div className="work">{p.sorotan}</div>
            </li>
          ))}
        </ul>

        <div>
          <SectionLabel>Dosen pendamping</SectionLabel>
          <ul className="people">
            <li className="person">
              <Portrait nama={dosenPendamping.nama} src={dosenPendamping.fotoPath} />
              <div>
                <p className="name">{dosenPendamping.nama}</p>
                <p className="role">{dosenPendamping.peran}</p>
              </div>
              <div className="work">Pembimbing riset</div>
            </li>
          </ul>

          <SectionLabel>Foto</SectionLabel>
          <p className="note">
            Foto belum tersedia; kartu memakai inisial sampai berkas diunggah ke
            <code className="mono">public/team/</code>.
          </p>

          <SectionLabel>Institusi</SectionLabel>
          <p className="note">
            {institusi.nama} — {institusi.prodi}. {institusi.jurusan}.
          </p>
        </div>
      </div>
    </Page>
  );
}
