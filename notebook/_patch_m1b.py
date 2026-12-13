# language: python, file: _patch_m1b.py, runtime: Python 3.11, platform: Windows x64
# M1b: naming awal-2023, eksplorasi recency pool[-k:], bootstrap FINAL, argmax note.
# Markdown + one code-cell append + one insert. Does NOT execute the notebook.
import nbformat, ast

NB = 'EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb'
nb = nbformat.read(NB, as_version=4)
cells = nb.cells
def src(i): return cells[i].source
def expect(i, needle):
    assert needle in src(i), f'cell {i} missing: {needle[:70]!r}'

def rep(s_, a, b):
    assert a in s_, f'replace target missing: {a[:70]!r}'
    return s_.replace(a, b)

# anchors
expect(77, '## 20. Adaptation')
expect(78, 'Aturan keputusan adaptasi')
expect(80, 'EKSPERIMEN ADAPTASI')
expect(115, 'best_adapt_row')
expect(126, '**RQ4 (Adaptasi')

# ---- 1. md 77: naming + direction + exploratory variant
s = src(77)
s = s.replace(
"""- **chronological_full** — TRAIN + potongan kronologis 2023, dilatih ulang dari nol""",
"""- **awal_2023_full** (label kode: `chronological_full`) — TRAIN + k baris **awal-2023**
  terawal yang tersedia di pool (01–bulan awal), dilatih ulang dari nol""")
s = s.replace(
"""- **chronological_recency** — data sama, bobot `exp(-0,3 x umur)` pada seluruh data latih
- **chronological_recency_5x** — sensitivitas: potongan baru diberi bobot 5x""",
"""- **awal_2023_recency** (`chronological_recency`) — data sama, bobot `exp(-0,3 x umur)`
  pada seluruh data latih (ini **bobot**, bukan urutan)
- **awal_2023_recency_5x** (`chronological_recency_5x`) — sensitivitas: bobot 5x""")
s += """
**Batasan desain (penting — jangan dibaca sebagai klaim recency).** Slice
kronologis di sini mengambil `POOL[:k]`, yaitu baris **paling awal** 2023 — yang
justru **terjauh dari holdout**, sementara acak tersebar rata di seluruh 60% awal
(rata-rata lebih dekat ke holdout). Jadi hasil H3 menjawab *"apakah data awal-2023
sebaik data acak"*, **bukan** apakah *data terbaru* lebih baik. Varian yang benar-benar
menguji urutan-terbaru adalah `POOL[-k:]` (k baris terakhir sebelum holdout) —
dijalankan sebagai **eksplorasi berlabel** di sel adaptasi, di luar aturan
pre-registered, dan tidak menggantikan aturan tersebut.
"""
cells[77].source = s

# ---- 2. md 78: append exploratory note at end (outside the rule)
s = src(78)
assert 'waktu penulisan' in s, 'penutup md 78 tidak ditemukan'
s += """
**Varian eksploratif (di luar aturan ini).** Setelah aturan di atas terkunci dan
dievaluasi, ditambahkan eksplorasi berlabel jelas `pool[-k:]` ("recency terbaru":
k baris 2023 terakhir sebelum holdout) untuk memeriksa apakah *urutan terbaru*
memberi hasil berbeda dari `POOL[:k]`. Eksplorasi ini **tidak mengubah** keputusan
H3 di atas dan dilaporkan apa adanya.
"""
cells[78].source = s

# ---- 3. code cell 80: append exploratory block at the end
s = src(80)
assert 'Kunci registry (kronologis_>_acak' in s
s += '''

# --- EKSPLORASI BERLABEL (di luar aturan pre-registered; lihat md sel 78) -------
# Variabel pool[-k:] = k baris 2023 TERAKHIR sebelum holdout -> benar-benar
# menguji "data terbaru", berbeda dari POOL[:k] (awal-2023) pada desain utama.
explor_rows = []
for frac in FRACTIONS:
    k = adapt_k(frac)
    if k == 0:
        continue
    late = POOL_ADAPT[-k:]
    r = fit_eval_adapt(np.concatenate([train_pos_idx, late]), None, HOLDOUT_ADAPT,
                       final24_pos_idx, 'recency_terbaru_pool_negatif_k', frac, k)
    r['exploratory'] = True
    explor_rows.append(r)
explor_df = pd.DataFrame(explor_rows)
print('\\n=== EKSPLORASI (BUKAN BAGIAN ATURAN): pool[-k:] = k baris 2023 TERAKHIR ===')
print(explor_df[['strategy', 'fraction', 'k_added',
                 'holdout_2023_macro_f1', 'FINAL_2024_macro_f1']].round(4).to_string(index=False))
_cmp = explor_df.set_index('fraction')['holdout_2023_macro_f1']
print('\\nPerbandingan terhadap awal-2023 (POOL[:k], desain utama):')
for frac in _cmp.index:
    print(f"  frac={frac:.0%}: terbaru={_cmp[frac]:.4f} vs awal="
          f"{piv_ad.loc[frac, 'chronological_full']:.4f} vs "
          f"acak_median={rand_df.loc[rand_df.fraction == frac, 'median'].iloc[0]:.4f}")
'''
cells[80].source = s
ast.parse(s)

# ---- 4. cell 115: argmax note
s = src(115)
assert 'Improvement from adaptation' in s
s += '''
# Catatan seleksi (jangan dibaca sebagai pemenang yang terbukti):
print(f"Holdout kandidat 20%: {dict(zip(CANDIDATE_STRATEGIES, [round(float(piv_ad.loc[0.20, c_]), 4) for c_ in CANDIDATE_STRATEGIES]))}"
      " -- selisih dua teratas ~0.0003 = seri; pemilihan memakai aturan argmax, bukan signifikansi.")
'''
cells[115].source = s
ast.parse(s)

# ---- 5. insert bootstrap FINAL cell after 115 (before md 116)
boot = nbformat.v4.new_code_cell('''# ============================================================
# BOOTSTRAP BERPASANGAN PER BULAN: DELTA FINAL (adaptasi vs tanpa adaptasi)
# ============================================================
# Klaim positif "adaptasi menaikkan skor FINAL" diberi CI: holdout 2023 hanya
# 258 baris, dan satu skor Macro F1 punya ketidakpastian sendiri. Delta FINAL
# di-bootstrap dengan blok bulan berpasangan (indeks resample sama untuk
# adaptasi & tanpa adaptasi) -> CI atas selisih, bukan sekadar beda titik.
# Prediksi dilatih sekali ulang per strategi (ringan: 1 model x 2 varian x 1 fraksi).
from sklearn.metrics import f1_score as _f1

def _fit_predict(train_pos, weights=None):
    pipe = make_pipe(MODEL_FACTORY[best_model_name]())
    Xtr_, Ytr_ = X.iloc[train_pos], Y[train_pos]
    if weights is None:
        pipe.fit(Xtr_, Ytr_)
    else:
        pipe.fit(Xtr_, Ytr_, clf__sample_weight=weights)
    return pipe.predict(X.iloc[final24_pos_idx])

_final_frac = float(best_adapt_row['fraction'])
_final_k = adapt_k(_final_frac)
_final_slice = POOL_ADAPT[:_final_k]                      # kandidat terpilih = awal-2023
_p_base = _fit_predict(train_pos_idx)
_p_adapt = _fit_predict(np.concatenate([train_pos_idx, _final_slice]))
_Yf = Y[final24_pos_idx]

_months = pd.Series(data_pos.loc[final24_pos_idx, 'start_date_parsed'].values).dt.to_period('M')
_uq = sorted(set(_months.astype(str)))
_bid = _months.astype(str).map({m: i for i, m in enumerate(_uq)}).values
_blocks = [np.flatnonzero(_bid == b) for b in sorted(set(_bid))]

_delta_pt = float(_f1(_Yf, _p_adapt, average='macro', zero_division=0)
                  - _f1(_Yf, _p_base, average='macro', zero_division=0))
_rng_bf = np.random.RandomState(RANDOM_SEED)
_deltas = []
for _ in range(1000):
    _sel = np.concatenate([_blocks[b] for b in _rng_bf.randint(0, len(_blocks), len(_blocks))])
    _deltas.append(float(_f1(_Yf[_sel], _p_adapt[_sel], average='macro', zero_division=0)
                         - _f1(_Yf[_sel], _p_base[_sel], average='macro', zero_division=0)))
_ci = np.percentile(_deltas, [2.5, 97.5])
final_boot = pd.DataFrame([{'strategy': best_adapt_row['strategy'], 'fraction': _final_frac,
                            'delta_FINAL': _delta_pt, 'ci_lo': _ci[0], 'ci_hi': _ci[1],
                            'n_boot': 1000, 'n_final': int(len(final24_pos_idx)),
                            'n_blok_bulan': len(_blocks)}])
save_table(final_boot, 't12_delta_final_block_bootstrap')
print('=== DELTA FINAL: ADAPTASI vs TANPA ADAPTASI (block bootstrap per bulan) ===')
print(final_boot.round(4).to_string(index=False))
print('CI 95% memuat 0? ', bool(_ci[0] <= 0 <= _ci[1]),
      '-> bila ya, klaim "adaptasi menaikkan FINAL" tidak berbeda dari nol pada taraf 5%.')
''')
cells.insert(116, boot)   # 115 stays, boot at 116; later indices shift +1 from 116

# ---- 6. md 126 was 126 -> now 127; label fixes only (numbers stay valid)
RQ4_IDX = 127
s = src(RQ4_IDX)
_st = s.find('**RQ4 (Adaptasi')
_en = s.find('**H4 (stabilitas importance')
assert _st > 0 and _en > _st, 'blok RQ4 tidak terpetakan'
new_rq4 = """**RQ4 (Adaptasi; semua angka = holdout seragam 40% terakhir 2023, sel 80; aturan H3 pre-registered di sel 78).**
(i) Manfaat menambah data 2023 paling kokoh terlihat dari distribusi acak: minimum 50
undian pada fraksi 5/10/20% = 0,4245 / 0,4402 / 0,4494, seluruhnya di atas
no-adaptation 0,4185 (fraksi 1%: minimum 0,3895, di bawahnya) -> manfaat jelas mulai
sekitar 5%, bukan 10%. Kurva awal-2023: 0,4185 -> 0,4330 (1%) -> 0,4266 (5%) ->
0,4981 (10%) -> 0,5244 (20%).
(ii) **Urutan awal-2023 tidak terbukti mengungguli acak**: aturan pre-registered
(awal-2023 > p90 50 undian pada >= 2/3 fraksi) terpenuhi hanya 1/3 -- hanya 20%
(0,524 vs p90 0,520; margin tipis 0,004, jangan dibaca sebagai dukungan parsial);
pada 10% 0,498 < p90 0,510; pada 5% 0,427 bahkan di bawah median acak 0,474.
**Batasan desain:** slice "kronologis" = `POOL[:k]`, yaitu baris awal-2023 yang justru
terjauh dari holdout, sedangkan acak tersebar di seluruh 60% awal (rata-rata lebih
dekat ke holdout) -- hasil ini menguji "apakah data awal-2023 sebaik data acak",
**bukan** recency. Varian `pool[-k:]` (k baris terakhir sebelum holdout) dijalankan
terpisah sebagai eksplorasi berlabel dan tidak mengubah aturan.
(iii) Kontrol kebaruan, per fraksi (deskriptif): awal-2023 > slice-2022 pada 3 dari 4
fraksi -- 1%: 0,433 vs 0,415 (+0,018); 5%: 0,427 vs 0,433 (kalah -0,006); 10%: 0,498
vs 0,447 (+0,051); 20%: 0,524 vs 0,470 (+0,054, selisih terbesar di fraksi besar).
Klaim "di semua fraksi" tidak berlaku.
(iv) Pembobotan recency tidak mengungguli retraining penuh (hanya fraksi 1%);
kontrol 20.1 konsisten: decay ~ bobot seragam (0,422 / 0,493 / 0,524 vs full_uniform
0,427 / 0,498 / 0,524 pada fraksi 5/10/20%).
(v) Peningkatan FINAL +0,0794 (0,4718 vs 0,3924) wajib disandingkan dengan median acak
20% 0,4656 (+0,0732): sekitar 92% keuntungan itu bisa dicapai slice acak; kontribusi
spesifik urutan hanya ~+0,006.
(vi) Seleksi di antara kandidat sungguhan memilih awal-2023 fraksi 20% (holdout
0,5244) dengan selisih 0,0003 vs recency 0,5241 = seri; pemilihan memakai aturan
argmax, bukan pemenang yang terbukti. FINAL(2024) dilaporkan sekali, bukan kriteria
pemilihan.

"""
cells[RQ4_IDX].source = s[:_st] + new_rq4 + s[_en:]

# validate all code cells
for i, c in enumerate(cells):
    if c.cell_type == 'code':
        t = c.source
        if t.strip() and not t.lstrip().startswith('%'):
            ast.parse(t)
nbformat.write(nb, NB)
print('patch M1b OK; cells =', len(cells))