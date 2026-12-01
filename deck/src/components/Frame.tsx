// src/components/Frame.tsx — kerangka halaman: header tipis, badan, kaki bernomor.
import type { ReactNode } from 'react';

export function Page({
  eyebrow,
  run,
  children,
}: {
  eyebrow: ReactNode;
  run?: ReactNode;
  children: ReactNode;
}) {
  return (
    <main className="stage">
      <header className="head">
        <div className="eyebrow">{eyebrow}</div>
        {run && <div className="run">{run}</div>}
      </header>
      <div className="body">{children}</div>
    </main>
  );
}

export function SectionLabel({ children }: { children: ReactNode }) {
  return <p className="label">{children}</p>;
}

export function Title({ children }: { children: ReactNode }) {
  return <h1 className="title">{children}</h1>;
}

/** Satu angka besar sebagai penanda halaman. */
export function FigureStat({
  value,
  unit,
  caption,
}: {
  value: string;
  unit?: string;
  caption: string;
}) {
  return (
    <div className="stat">
      <div className="stat-val">
        {value}
        {unit && <span className="stat-unit">{unit}</span>}
      </div>
      <div className="stat-cap">{caption}</div>
    </div>
  );
}
