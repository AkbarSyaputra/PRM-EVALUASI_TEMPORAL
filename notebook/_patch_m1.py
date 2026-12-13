# language: python, file: _patch_m1.py, runtime: Python 3.11, platform: Windows x64
# Patch M1: pre-register decision rule + uniform-holdout rewrite of adaptation cells.
# Run ONCE, then delete. Does NOT execute the notebook.
import nbformat, re, sys

NB = 'EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb'
nb = nbformat.read(NB, as_version=4)
cells = nb.cells

def src(i): return cells[i].source

def expect(i, needle):
    assert needle in src(i), f'cell {i} missing expected fragment: {needle[:60]!r}'

# ---------------------------------------------------------------- sanity anchors
expect(77, '## 20. Adaptation')
expect(78, 'def make_slice')
expect(79, 'EKSPERIMEN ADAPTASI')
expect(81, 'VARIABILITAS AKIBAT UKURAN SLICE')
expect(84, "g['remaining_2023_macro_f1']")
expect(85, 'Pengecekan H3 (otomatis)')
expect(107, '_hold = order_2023')
expect(114, 'best_adapt_row')
expect(125, '**RQ4 (Adaptasi).**')
expect(129, "('H3',")

# ---------------------------------------------------------------- 1. md 77 rewrite
cells[77].source = '''## 20. Adaptation

Menggunakan model yang dipilih di Bagian 16 (`best_model_name` = `LightGBM`,
seleksi bebas-threshold di VAL(2022)), kami menambahkan potongan data 2023 tersusun
kronologis (0%, 1%, 5%, 10%, 20%, **bukan diambil acak**) dan membandingkannya dengan
tiga kontrol:

- **no_adaptation** — model asli hanya-TRAIN (referensi baseline, diulang tiap fraksi)
- **chronological_full** — TRAIN + potongan kronologis 2023, dilatih ulang dari nol
- **chronological_recency** — data sama, bobot `exp(-0,3 x umur)` pada seluruh data latih
- **chronological_recency_5x** — sensitivitas: potongan baru diberi bobot 5x
- **random_slice_full** (kontrol urutan) — potongan **acak** seukuran sama,
  skor = **median 50 undian**; rentang dan p90 ikut dilaporkan
- **slice_2022_full** (kontrol kebaruan) — sebanyak k baris **2022 terbaru yang
  bertanggal sah** (tanpa sentinel presisi-tahun `01.01`)

**Desain evaluasi (perbaikan bug M1).** Semua strategi dievaluasi pada **holdout
seragam**: 40% terakhir 2023 yang **tidak pernah masuk slice mana pun**. Slice hanya
diambil dari 60% awal, dan `assert` anti-irisan dijalankan di dalam
`fit_eval_adapt`. Sebelum perbaikan ini, strategi acak dievaluasi pada sisa yang
dihitung dari slice kronologis — sebagian data latihnya sendiri ikut menjadi data uji
(fraksi 20%: ~103 dari 129 baris). FINAL(2024) tetap dilaporkan sekali, tidak dipakai
memilih strategi.

**Aturan keputusan H3 ditulis sebelum hasil dijalankan** — lihat markdown berikutnya.

**Incremental learning** (`partial_fit`) dipertimbangkan dan **tidak diimplementasikan**:
tidak ada base learner yang dipakai yang mendukung update multi-label incremental
melalui wrapper `SafeOVR` tanpa rekayasa substansial; lihat Bagian 28 (Limitations).
'''

# ---------------------------------------------------------------- 2. new pre-registered decision-rule markdown (insert after md 77)
rule_md = nbformat.v4.new_markdown_cell('''### Aturan keputusan adaptasi — DITULIS SEBELUM HASIL PERBAIKAN DIJALANKAN

**Konteks.** Review internal (M1) menemukan bug pada eksperimen Bagian 20:
`random_slice_full` dievaluasi pada `remaining_pos` yang dihitung dari slice
kronologis, padahal slice acak diambil dari himpunan `order_2023` yang sama —
sebagian data latih ikut menjadi data uji (fraksi 20%: ~103 dari 129 baris).
Bukti dari notebook sendiri: 0,6289 (tabel lama, bocor) vs median 0,5358 dari
20 undian yang dievaluasi jujur.

**Perbaikan yang diterapkan di sel berikutnya:** holdout seragam (40% terakhir 2023,
tidak pernah masuk slice mana pun), semua slice dari 60% awal, `assert` anti-irisan,
seluruh strategi dievaluasi pada holdout yang sama, strategi acak = median 50 undian,
kontrol 2022 = 2022 terbaru bertanggal sah, dan seleksi Bagian 26 hanya di antara
kandidat sungguhan (retraining penuh + dua varian recency).

**Aturan keputusan.** Kronologis dinyatakan **mengungguli acak** hanya bila:

> skor kronologis > **persentil ke-90** distribusi 50 undian acak pada **minimal 2 dari 3**
> fraksi (5%, 10%, 20%) pada holdout seragam.

Jika syarat tidak terpenuhi, naskah menulis **"urutan kronologis tidak terbukti
mengungguli acak"**. Hasil apa pun (lulus maupun tidak) adalah temuan yang sah dan
dilaporkan apa adanya.

**Catatan integritas.** Aturan ini ditulis sebelum sel eksekusi dijalankan, sebagai
respons terhadap temuan forking paths (nilai 2024 sudah terlihat pada iterasi
sebelumnya — lihat Limitations, "Integritas evaluasi"). Komit git sebelum eksekusi
menjadi bukti waktu penulisan.
''')
cells.insert(78, rule_md)
# indices after insert shift by +1 from 78 onward
AFTER = {78: 79, 79: 80, 81: 82, 84: 85, 85: 86, 107: 108, 114: 115, 125: 126, 129: 130}

# ---------------------------------------------------------------- 3. code cell (old 79 -> now 80) full rewrite
old_exp = src(AFTER[79])
assert 'EKSPERIMEN ADAPTASI' in old_exp
cells[AFTER[79]].source = '''# ============================================================
# EKSPERIMEN ADAPTASI - HOLDOUT SERAGAM (perbaikan bug M1)
# ============================================================
# BUG M1 (diperbaiki): versi sebelumnya mengevaluasi random_slice_full pada
# remaining_pos yang dihitung dari slice kronologis, padahal slice acak diambil
# dari order_2023 yang sama -> sebagian data latih ikut menjadi data uji
# (fraksi 20%: ~103 dari 129 baris). Bukti: 0.6289 (tabel lama, bocor) vs
# median 0.5358 dari 20 undian jujur.
# DESAIN BARU:
#   holdout = 40% terakhir order_2023 -> TIDAK PERNAH masuk slice mana pun
#   pool    = 60% awal order_2023     -> sumber semua slice (kronologis & acak)
#   k       = fraksi x len(order_2023) -> ukuran slice sama dengan versi lama
#   SEMUA strategi dievaluasi pada holdout yang sama (eval identik antar strategi)
#   strategi acak = median N_RANDOM_DRAW undian; p90/rentang ikut dilaporkan
#   assert anti-irisan dijalankan di dalam fit_eval_adapt (anti-M1)
# ATURAN KEPUTUSAN H3: lihat markdown "Aturan keputusan adaptasi" di atas sel ini
# (pre-registered sebelum sel ini dijalankan).

HOLDOUT_ADAPT = order_2023[int(0.6 * len(order_2023)):]
POOL_ADAPT = order_2023[:int(0.6 * len(order_2023))]
N_RANDOM_DRAW = 50

def adapt_k(frac):
    return int(round(frac * len(order_2023)))

_h, _p = set(HOLDOUT_ADAPT.tolist()), set(POOL_ADAPT.tolist())
assert len(_h & _p) == 0, 'M1: holdout dan pool slice beririsan'
assert _h | _p == set(order_2023.tolist()), 'M1: holdout + pool != order_2023'
print(f'Adaptation experiment uses: {best_model_name}')
print(f'Holdout seragam: {len(HOLDOUT_ADAPT)} baris (40% terakhir 2023, tidak pernah dipakai slice) | '
      f'pool slice: {len(POOL_ADAPT)} baris | undian acak: {N_RANDOM_DRAW}')

def fit_eval_adapt(train_pos, weights, eval_pos, final_pos, tag, fraction, k_added):
    # eval_pos WAJIB holdout seragam; assert anti-irisan (anti-M1)
    assert len(set(np.asarray(train_pos).tolist()) & set(np.asarray(eval_pos).tolist())) == 0, \\
        'M1: eval set beririsan dengan data latih'
    pipe = make_pipe(MODEL_FACTORY[best_model_name]())
    Xtr_, Ytr_ = X.iloc[train_pos], Y[train_pos]
    if weights is not None:
        pipe.fit(Xtr_, Ytr_, clf__sample_weight=weights)
    else:
        pipe.fit(Xtr_, Ytr_)
    out = {'strategy': tag, 'fraction': fraction, 'k_added': k_added}
    for split_name, pos in [('holdout_2023', eval_pos), ('FINAL_2024', final_pos)]:
        if len(pos) == 0:
            out[f'{split_name}_macro_f1'] = np.nan
            out[f'{split_name}_n'] = 0
            continue
        pred = pipe.predict(X.iloc[pos])
        out[f'{split_name}_macro_f1'] = f1_score(Y[pos], pred, average='macro', zero_division=0)
        out[f'{split_name}_n'] = len(pos)
    return out

# kontrol kebaruan diperbaiki: 2022 TERBARU yang bertanggal sah
# (versi lama: sort ascending atas semua baris -> didominasi sentinel 01.01)
d22_pos = np.where(val_idx)[0]
d22 = data_pos.loc[d22_pos].copy()
d22['_pos'] = d22_pos
d22['_is_year_only'] = d22['date_precision'].eq('year_only').values
d22_order = (d22.loc[~d22['_is_year_only']]
             .sort_values('start_date_parsed', ascending=False)['_pos'].values)
assert len(d22_order) >= adapt_k(0.20), 'pool 2022 bertanggal terlalu kecil untuk fraksi 20%'

adapt_rows, rand_rows = [], []
for frac in FRACTIONS:
    k = adapt_k(frac)
    chrono = POOL_ADAPT[:k]                      # kronologis = k baris 2023 terawal (pool)

    adapt_rows.append(fit_eval_adapt(train_pos_idx, None, HOLDOUT_ADAPT, final24_pos_idx,
                                     'no_adaptation', frac, 0))
    if k == 0:
        continue

    combined = np.concatenate([train_pos_idx, chrono])
    adapt_rows.append(fit_eval_adapt(combined, None, HOLDOUT_ADAPT, final24_pos_idx,
                                     'chronological_full', frac, k))
    # recency: peluruhan kontinu w = exp(-lambda*umur) atas SELURUH data latih
    all_years_c = np.concatenate([year[train_pos_idx], year[chrono]])
    w_decay = np.exp(-LAMBDA_RECENCY * np.maximum(2023 - all_years_c, 0))
    adapt_rows.append(fit_eval_adapt(combined, w_decay, HOLDOUT_ADAPT, final24_pos_idx,
                                     'chronological_recency', frac, k))
    w5 = np.ones(len(combined)); w5[-k:] = 5.0   # SENSITIVITAS: bobot 5x versi lama
    adapt_rows.append(fit_eval_adapt(combined, w5, HOLDOUT_ADAPT, final24_pos_idx,
                                     'chronological_recency_5x', frac, k))

    adapt_rows.append(fit_eval_adapt(np.concatenate([train_pos_idx, d22_order[:k]]), None,
                                     HOLDOUT_ADAPT, final24_pos_idx,
                                     'slice_2022_full', frac, k))

    # strategi acak = median N_RANDOM_DRAW undian, semua pada holdout yang sama
    draw_scores, draw_final = [], []
    for _ in range(N_RANDOM_DRAW):
        rand_slice = rng_adapt.choice(POOL_ADAPT, size=k, replace=False)
        assert set(rand_slice.tolist()) & _h == set(), 'M1: slice acak menyentuh holdout'
        r_out = fit_eval_adapt(np.concatenate([train_pos_idx, rand_slice]), None,
                               HOLDOUT_ADAPT, final24_pos_idx, 'random_draw', frac, k)
        draw_scores.append(r_out['holdout_2023_macro_f1'])
        draw_final.append(r_out['FINAL_2024_macro_f1'])
    rand_rows.append({'fraction': frac, 'k': k, 'n_draw': N_RANDOM_DRAW,
                      'median': float(np.median(draw_scores)),
                      'p90': float(np.percentile(draw_scores, 90)),
                      'min': float(np.min(draw_scores)), 'max': float(np.max(draw_scores)),
                      'std': float(np.std(draw_scores)),
                      'FINAL_median': float(np.median(draw_final))})
    adapt_rows.append({'strategy': 'random_slice_full', 'fraction': frac, 'k_added': k,
                       'holdout_2023_macro_f1': float(np.median(draw_scores)),
                       'holdout_2023_n': int(len(HOLDOUT_ADAPT)),
                       'FINAL_2024_macro_f1': float(np.median(draw_final)),
                       'FINAL_2024_n': int(len(final24_pos_idx))})

adapt_df = pd.DataFrame(adapt_rows)
rand_df = pd.DataFrame(rand_rows)

print('\\n=== TABEL ADAPTASI (holdout seragam: 40% terakhir 2023) ===')
print(adapt_df[['strategy', 'fraction', 'k_added',
                'holdout_2023_macro_f1', 'FINAL_2024_macro_f1']].round(4).to_string(index=False))
print('\\n=== DISTRIBUNSI ACAK (%d undian, holdout seragam) ===' % N_RANDOM_DRAW)
print(rand_df.round(4).to_string(index=False))

print('\\n=== H3: KRONOLOGIS VS ACAK (aturan pre-registered) ===')
piv_ad = adapt_df.pivot(index='fraction', columns='strategy', values='holdout_2023_macro_f1')

# ATURAN KEPUTUSAN (ditulis sebelum hasil dijalankan; lihat markdown di atas sel ini):
# kronologis mengungguli acak HANYA BILA skor kronologis > p90 (50 undian acak)
# pada >= 2 dari 3 fraksi (5/10/20%).
rule_rows = []
for _, rr in rand_df.iterrows():
    frac = rr['fraction']
    chrono_score = float(piv_ad.loc[frac, 'chronological_full'])
    rule_rows.append({'fraction': frac, 'kronologis': chrono_score,
                      'acak_median': rr['median'], 'acak_p90': rr['p90'],
                      'kronologis_gt_p90': bool(chrono_score > rr['p90'])})
rule_df = pd.DataFrame(rule_rows)
print(rule_df.round(4).to_string(index=False))
n_beats = int(rule_df['kronologis_gt_p90'].sum())
h3_chrono_beats_random = bool(n_beats >= 2)
print(f'\\nFraksi kronologis > p90 acak: {n_beats}/3 (syarat: >= 2/3)')
print(f'H3 kronologis > acak (aturan pre-registered)? {h3_chrono_beats_random}')
print('Jika False: naskah menulis "urutan kronologis tidak terbukti mengungguli acak" -- '
      'hasil apa pun adalah temuan yang sah.')

# kontrol kebaruan & recency: kunci registry dipertahankan, semantics diperbarui
verdicts = []
for frac in FRACTIONS:
    if frac == 0.0 or frac not in piv_ad.index:
        continue
    r = piv_ad.loc[frac]
    verdicts.append({'fraction': frac,
                     'kronologis_>_acak': h3_chrono_beats_random,  # = aturan pre-registered
                     'kronologis_>_2022': bool(r['chronological_full'] > r['slice_2022_full']),
                     'recency_>_full': bool(r['chronological_recency'] > r['chronological_full'])})
verdict_df = pd.DataFrame(verdicts)
print('\\n' + verdict_df.to_string(index=False))
adapt_verdict = verdict_df.all().drop('fraction')
print('\\nKunci registry (kronologis_>_acak = aturan pre-registered):')
print(adapt_verdict.to_string())
'''

# ---------------------------------------------------------------- 4. old 81 -> 82: variability cell now summarizes rand_df
cells[AFTER[81]].source = '''# ============================================================
# VARIABILITAS AKIBAT KOMPOSISI SLICE (diringkas dari 50 undian sel sebelumnya)
# ============================================================
# Variabel estimator tidak mempengaruhi hasil (LogReg deterministik, boosting
# dengan seed tetap); variabilitas sebenarnya berasal dari KOMPOSISI slice.
# Kini memakai kembali rand_df (50 undian, holdout seragam) -- versi lama
# mengulang 20 undian pada eval yang tidak seragam.
var_df = rand_df[['fraction', 'k', 'n_draw', 'median', 'p90', 'min', 'max', 'std']].copy()
print('=== VARIABILITAS AKIBAT KOMPOSISI SLICE (%d undian per fraksi, holdout seragam) ==='
      % N_RANDOM_DRAW)
print(var_df.round(4).to_string(index=False))
print('\\nRentang ini adalah ketidakpastian yang harus dikutip bersama setiap angka adaptasi.')

print('\\n=== POSISI SLICE KRONOLOGIS TERHADAP DISTRIBUNSI SLICE ACAK ===')
for _, rr in rand_df.iterrows():
    frac = rr['fraction']
    chrono_score = float(piv_ad.loc[frac, 'chronological_full'])
    in_range = rr['min'] <= chrono_score <= rr['max']
    print(f'  frac={frac:.2f}: kronologis={chrono_score:.4f} | '
          f'acak [{rr["min"]:.4f}, {rr["max"]:.4f}] p90={rr["p90"]:.4f} | '
          f'{("DALAM rentang noise" if in_range else "di LUAR rentang noise")}')
'''

# ---------------------------------------------------------------- 5. old 84 -> 85: plot column rename
s = src(AFTER[84])
assert s.count("g['remaining_2023_macro_f1']") == 1
cells[AFTER[84]].source = (s.replace("g['remaining_2023_macro_f1']", "g['holdout_2023_macro_f1']")
                             .replace("(a) Remaining 2023  \\u2014 used to select the strategy",
                                      "(a) Holdout 2023 (40% terakhir)  \\u2014 used to select the strategy")
                             .replace("(a) Remaining 2023  — used to select the strategy",
                                      "(a) Holdout 2023 (40% terakhir)  — used to select the strategy"))

# ---------------------------------------------------------------- 6. old 85 -> 86: md pengecekan H3
cells[AFTER[85]].source = '''**Pengecekan H3 (otomatis).** Kesimpulan H3 mengikuti aturan pre-registered di atas
Bagian 20: kronologis dianggap mengungguli acak hanya bila skornya > p90 dari 50
undian acak pada minimal 2 dari 3 fraksi, semuanya pada **holdout seragam** (40%
terakhir 2023, tidak pernah masuk slice mana pun). Kontrol slice 2022 memakai baris
2022 terbaru yang bertanggal sah. FINAL(2024) hanya dilaporkan, tidak dipakai memilih
strategi. Median + rentang 50 undian wajib dikutip berdampingan dengan angka tunggal.
'''

# ---------------------------------------------------------------- 7. old 107 -> 108: control 20.1 harmonized
s = src(AFTER[107])
assert '_hold = order_2023[int(0.6 * len(order_2023)):]' in s
s = s.replace('_hold = order_2023[int(0.6 * len(order_2023)):]          # 40% terakhir 2023, tidak pernah dipakai slice (maks 20%)',
              '_hold = HOLDOUT_ADAPT                                    # 40% terakhir 2023 (definisi sama dengan sel 20)')
s = s.replace("chrono = make_slice(order_2023, frac, 'chronological'); k = len(chrono)",
              "k = adapt_k(frac); chrono = POOL_ADAPT[:k]")
s = s.replace("r['remaining_2023_macro_f1']", "r['holdout_2023_macro_f1']")
cells[AFTER[107]].source = s

# ---------------------------------------------------------------- 8. old 114 -> 115: selection pool fixed
s2 = src(AFTER[114])
assert 'best_adapt_row' in s2
new114 = s2.replace(
    """best_adapt_row = (adapt_df[adapt_df['strategy'] != 'no_adaptation']
                   .sort_values('remaining_2023_macro_f1', ascending=False)
                   .iloc[0])""",
    """# SELEKSI HANYA DI ANTARA KANDIDAT SUNGGUHAN (perbaikan M1):
# kontrol (random_slice_full, slice_2022_full) dan baseline bukan kandidat.
CANDIDATE_STRATEGIES = ['chronological_full', 'chronological_recency',
                        'chronological_recency_5x']
best_adapt_row = (adapt_df[adapt_df['strategy'].isin(CANDIDATE_STRATEGIES)]
                   .sort_values('holdout_2023_macro_f1', ascending=False)
                   .iloc[0])"""
)
assert new114 != s2, 'replace best_adapt_row gagal'
new114 = new114.replace(
    'print(f"\\nStrategi/fraksi adaptasi terbaik DIPILIH berdasarkan performa pada sisa data 2023 "\n'
    '      f"(remaining_2023_macro_f1), BUKAN berdasarkan FINAL(2024):")',
    'print(f"\\nStrategi/fraksi adaptasi terbaik DIPILIH berdasarkan holdout seragam (40% terakhir "\n'
    '      f"2023, kolom holdout_2023_macro_f1), BUKAN berdasarkan FINAL(2024). Kandidat: "\n'
    '      f"{CANDIDATE_STRATEGIES}; kontrol acak/2022 dikeluarkan dari seleksi:")'
)
assert 'holdout seragam (40% terakhir' in new114, 'replace print seleksi gagal'
new114 = new114.replace("remaining_2023_macro_f1", "holdout_2023_macro_f1")
cells[AFTER[114]].source = new114

# ---------------------------------------------------------------- 9. registry labels (old 129 -> 130)
s = src(AFTER[129])
assert "('H3'," in s
s = re.sub(r"\('H3',\s*'Slice kronologis > slice acak \(semua fraksi\)'",
           "('H3', 'Kronologis > p90 acak (50 undian) di >=2/3 fraksi [pre-registered, holdout seragam]'", s)
s = re.sub(r"\('H3',\s*'Slice kronologis > slice 2022 \(semua fraksi\)'",
           "('H3', 'Kronologis > slice 2022 (kontrol: 2022 terbaru bertanggal sah)'", s)
cells[AFTER[129]].source = s

# ---------------------------------------------------------------- 10. md 80 (variabilitas antar-seed) -> after insert index 81? md 80 is old 80 -> AFTER not mapped; find it
# old 80 = '### Variabilitas antar-seed' -> after insert becomes 81
assert 'Variabilitas antar-seed' in cells[81].source, cells[81].source[:80]
cells[81].source = '''### Variabilitas komposisi slice

Fraksi 5% hanya menambah puluhan insiden. Kesimpulan yang berdiri di atas satu angka
tidak dapat dipertahankan; strategi acak dievaluasi dengan **50 undian** pada holdout
seragam dan hasilnya dilaporkan sebagai **median + p90 + rentang** (sel berikutnya).
'''

# ---------------------------------------------------------------- validate + write
assert len(nb.cells) == 134, len(nb.cells)
# no stale remaining_2023 keys in code except allowed prose
for i, c in enumerate(nb.cells):
    if c.cell_type == 'code' and 'remaining_2023_macro_f1' in c.source:
        print('WARN remaining_2023 in cell', i)
nbformat.write(nb, NB)
print('patched OK; cells =', len(nb.cells))