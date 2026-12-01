// src/pages/Perbandingan.tsx — halaman 6: model vs baseline all-ones.
import { Page, SectionLabel, Title, FigureStat } from '../components/Frame';
import { models } from '../data/models';
import { BarList } from '../components/charts';
import { fmt } from '../format';

const ALL_ONES = { val2022: 0.4094, test2023: 0.4802, final2024: 0.4681 } as const;

const SHORT: Record<string, string> = {
  LogReg_OVR: 'Logistic Reg.',
  RandomForest: 'Random Forest',
  ExtraTrees: 'Extra Trees',
  HistGB: 'HistGB',
  XGBoost: 'XGBoost',
  LightGBM: 'LightGBM',
  CatBoost: 'CatBoost',
  LinearSVM: 'Linear SVM',
};

/** Jumlah model yang Macro F1-nya melampaui all-ones pada tiap split. */
function menang(split: keyof typeof ALL_ONES) {
  return models.filter((m) => m.macroF1[split] > ALL_ONES[split]).length;
}

export function Perbandingan() {
  return (
    <Page eyebrow={<>06 · Model</>} run="T1 · seed 42">
      <div>
        <Title>Tebakan semua-positif sulit dikalahkan</Title>
      </div>

      <div className="stat-row">
        <FigureStat value={`${menang('val2022')}/8`} caption="menang di VAL 2022" />
        <FigureStat value={`${menang('test2023')}/8`} caption="menang di TEST 2023" />
        <FigureStat value={`${menang('final2024')}/8`} caption="menang di FINAL 2024" />
        <FigureStat value="+0,014" caption="margin terbaik (LogReg, TEST)" />
      </div>

      <div className="split a">
        <div>
          <SectionLabel>Macro F1 FINAL 2024 · garis = all-ones {fmt(ALL_ONES.final2024, 3)}</SectionLabel>
          <BarList
            items={models.map((m) => ({
              label: SHORT[m.kode],
              value: m.macroF1.final2024,
              tone: m.kode === 'LogReg_OVR' ? 'accent' : 'muted',
            }))}
            digits={3}
            threshold={ALL_ONES.final2024}
            thresholdLabel={`all-ones ${fmt(ALL_ONES.final2024, 3)}`}
          />
          <p className="note" style={{ marginTop: 8 }}>
            Tidak satu pun batang melewati garis. Model terbaik (CatBoost 0,425) masih 0,043 di
            bawah tebakan konstan.
          </p>
        </div>

        <div>
          <SectionLabel>All-ones sebagai lantai</SectionLabel>
          <table className="table">
            <thead>
              <tr>
                <th>Split</th>
                <th className="r">all-ones</th>
                <th className="r">model terbaik</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>VAL 2022</td>
                <td className="r num">{fmt(ALL_ONES.val2022, 3)}</td>
                <td className="r num strong">0,519 · LogReg</td>
              </tr>
              <tr>
                <td>TEST 2023</td>
                <td className="r num">{fmt(ALL_ONES.test2023, 3)}</td>
                <td className="r num strong">0,494 · LogReg</td>
              </tr>
              <tr>
                <td>FINAL 2024 *</td>
                <td className="r num">{fmt(ALL_ONES.final2024, 3)}</td>
                <td className="r num dim">0,425 · CatBoost</td>
              </tr>
            </tbody>
          </table>
          <p className="note" style={{ marginTop: 8 }}>
            Prevalensi-top1 hanya 0,076 — pembanding yang terlalu lunak. Patokan sebenarnya adalah
            tebakan konstan.
          </p>
          <p className="note" style={{ marginTop: 6 }}>
            * 2024 eksploratif, belum dikunci.
          </p>
        </div>
      </div>
    </Page>
  );
}
