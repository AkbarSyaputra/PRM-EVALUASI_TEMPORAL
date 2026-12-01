// src/pages/DataPenting.tsx — halaman 7: yang bergeser.
import { Page, SectionLabel, Title } from '../components/Frame';
import { prevalensiLabel, missingness, missingnessFitur, shift, acakVsTemporal } from '../data/penting';
import { LineChart, BarList, Legend } from '../components/charts';
import { fmt } from '../format';

export function DataPenting() {
  const rare = prevalensiLabel.find((r) => r.label === 'Ransomware')!;
  const hijack = prevalensiLabel.find((r) => r.label === 'Hijacking with Misuse')!;

  return (
    <Page eyebrow={<>07 · Pergeseran</>} run="3.321 insiden">
      <div>
        <Title>Label yang jarang menjadi mayoritas</Title>
      </div>

      <div className="split a">
        <div>
          <SectionLabel>Prevalensi label, %</SectionLabel>
          <LineChart
            series={[
              { name: 'Ransomware', values: [rare.train, rare.val2022, rare.test2023, rare.final2024] },
              { name: 'Hijacking with Misuse', values: [hijack.train, hijack.val2022, hijack.test2023, hijack.final2024], tone: 'muted' },
            ]}
            xLabels={['≤2021', '2022', '2023', '2024 *']}
            yMax={80}
            caption="Prevalensi Ransomware dan Hijacking with Misuse per periode"
          />
          <Legend
            items={[
              { name: 'Ransomware' },
              { name: 'Hijacking with Misuse', tone: 'muted' },
            ]}
            values={['1,6 → 31,5%', '33,9 → 74,4%']}
          />
        </div>

        <div>
          <SectionLabel>Kekosongan fitur kunci, %</SectionLabel>
          <BarList
            items={missingnessFitur.map((f) => ({
              label: f.label.replace(/_/g, ' '),
              value: missingness[3][f.key] as number,
            }))}
            digits={1}
          />
          <p className="note" style={{ marginTop: 8 }}>
            Nilai 2024. Empat dari enam kolom kunci kosong di lebih dari separuh insiden.
          </p>
        </div>
      </div>

      <div className="split b">
        <div>
          <SectionLabel>Pergeseran terhadap TRAIN (JSD)</SectionLabel>
          <BarList
            items={shift.map((s) => ({
              label: s.pasangan.replace('(≤2021) ', '').replace(' (2022)', '').replace(' (2023)', '').replace(' (2024)*', ' *'),
              value: s.jsdRata,
              tone: s.pasangan.startsWith('TEST') ? 'muted' : 'accent',
            }))}
            digits={3}
          />
        </div>

        <div>
          <SectionLabel>Acak vs temporal</SectionLabel>
          <BarList
            items={[
              { label: 'Acak 80/20 · 30 seed', value: acakVsTemporal.acak.macroF1, tone: 'muted' },
              { label: 'Temporal VAL 2022', value: acakVsTemporal.temporal.macroF1 },
            ]}
            digits={3}
          />
          <p className="note" style={{ marginTop: 8 }}>
            Beda +{fmt(acakVsTemporal.selisih, 3)}. Split acak bocor waktu, bukan estimasi
            generalisasi.
          </p>
        </div>
      </div>
    </Page>
  );
}
