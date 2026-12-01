// src/components/charts.tsx — dua grafik kecil: batang horizontal dan garis.
import { fixed } from '../format';

/* ---------- Batang horizontal (HTML) ---------- */

export interface BarItem {
  label: string;
  value: number;
  tone?: 'accent' | 'muted';
}

export function BarList({
  items,
  unit = '',
  digits = 2,
  threshold,
  thresholdLabel,
}: {
  items: BarItem[];
  unit?: string;
  digits?: number;
  threshold?: number;
  thresholdLabel?: string;
}) {
  const max = Math.max(...items.map((i) => i.value), threshold ?? 0);

  return (
    <div className="barlist">
      {items.map((it) => (
        <div className="barlist-row" key={it.label}>
          <span className="barlist-name">{it.label}</span>
          <span className="barlist-track">
            <span
              className={`barlist-fill ${it.tone === 'muted' ? 'muted' : ''}`}
              style={{ width: `${(it.value / max) * 100}%` }}
            />
            {threshold !== undefined && (
              <span
                className="barlist-thresh"
                style={{ left: `${(threshold / max) * 100}%` }}
                title={thresholdLabel}
              />
            )}
          </span>
          <span className="barlist-val">
            {fixed(it.value, digits)}
            {unit}
          </span>
        </div>
      ))}
    </div>
  );
}

/* ---------- Garis (SVG) ---------- */

export interface LineSeries {
  name: string;
  values: number[];
  tone?: 'accent' | 'muted';
}

export function LineChart({
  series,
  xLabels,
  yMax,
  yUnit = '%',
  caption,
}: {
  series: LineSeries[];
  xLabels: string[];
  yMax: number;
  yUnit?: string;
  caption: string;
}) {
  const w = 430;
  const h = 158;
  const padL = 34;
  const padR = 24;
  const padT = 14;
  const padB = 26;

  const x = (i: number) =>
    padL + (i * (w - padL - padR)) / Math.max(xLabels.length - 1, 1);
  const y = (v: number) => padT + (1 - v / yMax) * (h - padT - padB);

  return (
    <svg className="linechart" viewBox={`0 0 ${w} ${h}`} role="img" aria-label={caption}>
      <title>{caption}</title>

      {[0, yMax / 2, yMax].map((t) => (
        <g key={t}>
          <line x1={padL} x2={w - padR} y1={y(t)} y2={y(t)} stroke="var(--rule)" />
          <text x={padL - 6} y={y(t) + 3} textAnchor="end" className="ch-axis">
            {fixed(t, 0)}
            {yUnit}
          </text>
        </g>
      ))}

      {xLabels.map((l, i) => (
        <text key={l} x={x(i)} y={h - 8} textAnchor="middle" className="ch-axis">
          {l}
        </text>
      ))}

      {series.map((s) => {
        const d = s.values.map((v, i) => `${i === 0 ? 'M' : 'L'}${x(i)} ${y(v)}`).join(' ');
        const last = s.values[s.values.length - 1];
        return (
          <g key={s.name}>
            <path
              d={d}
              fill="none"
              stroke={s.tone === 'muted' ? 'var(--muted)' : 'var(--accent)'}
              strokeWidth={1.8}
              strokeLinejoin="round"
              strokeLinecap="round"
            />
            {s.values.map((v, i) => (
              <circle
                key={i}
                cx={x(i)}
                cy={y(v)}
                r={2.4}
                fill={s.tone === 'muted' ? 'var(--muted)' : 'var(--accent)'}
              />
            ))}
            <circle
              cx={x(s.values.length - 1)}
              cy={y(last)}
              r={4}
              fill={s.tone === 'muted' ? 'var(--muted)' : 'var(--accent)'}
            />
          </g>
        );
      })}
    </svg>
  );
}

export function Legend({
  items,
  values,
}: {
  items: { name: string; tone?: 'accent' | 'muted' }[];
  values: string[];
}) {
  return (
    <ul className="legend">
      {items.map((it, i) => (
        <li key={it.name}>
          <span className={`swatch ${it.tone === 'muted' ? 'muted' : ''}`} />
          <span className="legend-name">{it.name}</span>
          <b>{values[i]}</b>
        </li>
      ))}
    </ul>
  );
}
