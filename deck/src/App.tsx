// src/App.tsx — pager 10 halaman: keyboard ←/→, Home/End, swipe.
import { useCallback, useEffect, useRef, useState } from 'react';
import { pages } from './data/meta';
import { Sampul } from './pages/Sampul';
import { Tim } from './pages/Tim';
import { BaganAlur } from './pages/BaganAlur';
import { Kemajuan } from './pages/Kemajuan';
import { Kendala } from './pages/Kendala';
import { Perbandingan } from './pages/Perbandingan';
import { DataPenting } from './pages/DataPenting';
import { Solusi } from './pages/Solusi';
import { Rencana } from './pages/Rencana';
import { Penutup } from './pages/Penutup';

const pageComponents = [
  Sampul,
  Tim,
  BaganAlur,
  Kemajuan,
  Kendala,
  Perbandingan,
  DataPenting,
  Solusi,
  Rencana,
  Penutup,
];

export default function App() {
  const [index, setIndex] = useState(0);
  const touch = useRef<{ x: number; y: number } | null>(null);

  const next = useCallback(() => setIndex((i) => Math.min(i + 1, pages.length - 1)), []);
  const prev = useCallback(() => setIndex((i) => Math.max(i - 1, 0)), []);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      const t = e.target as HTMLElement | null;
      if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA')) return;
      if (e.key === 'ArrowRight' || e.key === 'PageDown') {
        e.preventDefault();
        next();
      } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
        e.preventDefault();
        prev();
      } else if (e.key === 'Home') {
        setIndex(0);
      } else if (e.key === 'End') {
        setIndex(pages.length - 1);
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [next, prev]);

  const onTouchStart = (e: React.TouchEvent) => {
    const t = e.touches[0];
    touch.current = { x: t.clientX, y: t.clientY };
  };

  const onTouchEnd = (e: React.TouchEvent) => {
    const start = touch.current;
    touch.current = null;
    if (!start) return;
    const t = e.changedTouches[0];
    const dx = t.clientX - start.x;
    const dy = t.clientY - start.y;
    if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) {
      if (dx < 0) next();
      else prev();
    }
  };

  const Current = pageComponents[index];
  const page = pages[index];

  return (
    <div className="page" onTouchStart={onTouchStart} onTouchEnd={onTouchEnd}>
      <Current />

      <nav className="nav" aria-label="Navigasi halaman">
        <span className="who">
          {String(index + 1).padStart(2, '0')} / {pages.length} — {page.judul}
        </span>
        <ol className="nums">
          {pages.map((p, i) => (
            <li key={p.no}>
              <button
                type="button"
                aria-current={i === index}
                aria-label={`Halaman ${i + 1}: ${p.judul}`}
                onClick={() => setIndex(i)}
              >
                {String(i + 1).padStart(2, '0')}
              </button>
            </li>
          ))}
        </ol>
        <div className="move">
          <button type="button" onClick={prev} disabled={index === 0} aria-label="Halaman sebelumnya">
            ← Sebelumnya
          </button>
          <button type="button" onClick={next} disabled={index === pages.length - 1} aria-label="Halaman berikutnya">
            Berikutnya →
          </button>
        </div>
      </nav>

      <p className="sr-only" role="status" aria-live="polite">
        {`Halaman ${index + 1} dari ${pages.length}: ${page.judul}`}
      </p>
    </div>
  );
}
