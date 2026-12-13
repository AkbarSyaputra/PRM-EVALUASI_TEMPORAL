# language: python, file: _patch_m56789.py, runtime: Python 3.11, platform: Windows x64
# M5: fixed-test-2023 estimand guardrail (18 run, AUROC + eligible labels).
# M6: label-shift assumption + CI 12/16 count. M7: shared bootstrap picks + rng fix.
# M8: coding-lag claim narrowed to 26.2 finding. M9: row-drop sensitivity honest.
# Does NOT execute the notebook.
import nbformat, ast

NB = 'EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb'
nb = nbformat.read(NB, as_version=4)
cells = nb.cells
def src(i): return cells[i].source
def rep(s_, a, b):
    assert a in s_, f'target missing: {a[:70]!r}'
    return s_.replace(a, b, 1)

# anchors (before insert)
assert src(61).startswith('# WALK-FORWARD') and 'H1 ROLLING-ORIGIN' in src(61)
assert src(68).startswith('## 19. Robustness')
assert src(70).startswith('### 19.1')
assert 't12_bootstrap_berpasangan_prauc' in src(102)
assert 'rng_miss.choice' in src(43)
assert src(127).startswith('## 27. Discussion')

# ================= M5: insert md + code after cell 61 ====================
m5_md = nbformat.v4.new_markdown_cell('''### 19.4 — Pagar estimand H1 (M5): tahun uji TETAP 2023

Desain rolling-origin di atas memvariasikan horizon, tahun uji, **dan** ukuran kumpulan
data latih (158 → 1899 baris) sekaligus; referensi VAL(2022) konstan. Selain itu aturan
kelayakan lipatan tidak memeriksa jumlah positif per label (Ransomware = 0 positif
sampai 2016 → F1-nya 0 dan menekan skor tahun awal). Pagar ini menjawab kritik estimand
dengan **tahun uji tetap 2023** (semua label ≥10 positif: Ransomware 214,
Hijacking with Misuse 522) dan akhir data latih divariasikan ≤2017…≤2022:

- respons utama: **AUROC makro** (bebas threshold, bebas prevalensi) atas label
  **eligible** (≥10 positif di 2023); Macro F1 eligible dilaporkan pendamping
- konfound ukuran latih **masih** menetap dengan horizon (latih lebih kecil = h lebih
  besar) — tidak bisa dihilangkan tanpa subsampling; dicatat sebagai batasan
- ini **pagar estimand, bukan pengganti** H1 rolling-origin; verdict H1 tidak diubah
''')
m5_code = nbformat.v4.new_code_cell('''# ============================================================
# 19.4 PAGAR ESTIMAND H1 (M5): TAHUN UJI TETAP 2023
# ============================================================
# Tahun uji tetap -> kesulitan uji konstan; horizon divariasikan lewat akhir latih.
# Label eligible: >=10 positif di 2023. Respons: AUROC makro (primer) + Macro F1 (pendamping).
FIXED_TEST_YEAR = 2023
M5_TRAIN_ENDS = [2017, 2018, 2019, 2020, 2021, 2022]
M5_MODELS = sorted({'LogReg_OVR', best_model_name, 'XGBoost'} & set(MODEL_FACTORY))

_pos2023 = Y[test23_pos_idx].sum(axis=0)
m5_elig = _pos2023 >= MIN_POS_PER_LABEL          # >=10 positif di 2023 (aturan utama)
assert m5_elig.sum() >= 4, 'label eligible terlalu sedikit untuk AUROC makro'
print(f'Label eligible di 2023 (>= {MIN_POS_PER_LABEL} positif): '
      f'{int(m5_elig.sum())}/{len(m5_elig)} -- '
      f'{[str(c) for c, ok_ in zip(mlb.classes_, m5_elig) if ok_]}')

def m5_macro_auroc(Y_true, P):
    """AUROC makro hanya atas label eligible; label non-eligible dikeluarkan dari rata2."""
    vals = []
    for j in np.where(m5_elig)[0]:
        y_ = Y_true[:, j]
        if len(np.unique(y_)) < 2:
            continue
        vals.append(roc_auc_score(y_, P[:, j]))
    return float(np.mean(vals))

def m5_macro_f1(Y_true, Y_pred):
    vals = []
    for j in np.where(m5_elig)[0]:
        vals.append(f1_score(Y_true[:, j], Y_pred[:, j], zero_division=0))
    return float(np.mean(vals))

m5_rows = []
for _m in M5_MODELS:
    for _end in M5_TRAIN_ENDS:
        _tr = year <= _end
        if _tr.sum() < MIN_TRAIN:
            continue
        _pipe = make_pipe(MODEL_FACTORY[_m]())
        _Yhat = (_P >= 0.5).astype(int)
        m5_rows.append({'model': _m, 'train_end': _end,
                        'horizon': FIXED_TEST_YEAR - _end, 'n_train': int(_tr.sum()),
                        'auroc_macro': m5_macro_auroc(_Yh, _P),
                        'macro_f1_eligible': m5_macro_f1(_Yh, _Yhat)})
m5_df = pd.DataFrame(m5_rows)
save_table(m5_df, 't13_H1_pagar_estimand_fixed2023')
print('\\n=== M5: TAHUN UJI TETAP 2023, AKHIR LATIH VARIATIF (AUROC makro, label eligible) ===')
print(m5_df.pivot(index='train_end', columns='model',
                  values='auroc_macro').round(4).to_string())
print('\\nSlope AUROC vs horizon (per model, OLS titik):')
m5_slopes = {}
for _m, g in m5_df.groupby('model'):
    _sl = float(np.polyfit(g['horizon'], g['auroc_macro'], 1)[0])
    m5_slopes[_m] = _sl
    print(f'  {_m}: AUROC {g.sort_values("horizon")["auroc_macro"].round(4).tolist()} | '
          f'slope {_sl:+.4f}/tahun')
print('Catatan: n_train menurun 158->1899 saat horizon naik 1..6; konfund ukuran latih '
      'menetap dan dicatat sebagai batasan (mengganti horizon H1 rolling, bukan verdict).')
''')
cells.insert(80, m5_code)
cells.insert(80, m5_md)
# indices after 79 shift +2 (hanya untuk sel asli > 79)
def I(old): return old + 2 if old > 79 else old

# ================= M6: label-shift assumption in md 19.1 =================
i = I(70)
s = src(i)
s = rep(s, 'Selisih terhadap skor mentah adalah komponen komposisi.',
        '''Selisih terhadap skor mentah adalah komponen komposisi.

**Asumsi.** Reweighting hanya menyamakan **prevalensi marginal per label** — ia sah
hanya di bawah **asumsi label shift murni**; pada data ini justru ada pergeseran
covariate/missingness besar (`cyber_conflict_issue` 33% → 83%), yang terserap ke
komponen "kualitas". Semua klaim dekomposisi di bawah dibaca **"di bawah asumsi
label shift"**.''')
cells[i].source = s

# ================= M6: RQ3 point 2 CI count in Discussion =================
i = I(127)
s = src(i)
s = rep(s, '''2. Dekomposisi (Bagian 19.1): kualitas like-for-like memburuk pada **16 dari 16** pasangan model x periode (CatBoost-FINAL hanya +0,001).''',
        '''2. Dekomposisi (Bagian 19.1, **di bawah asumsi label shift**): kualitas like-for-like
memburuk pada **16 dari 16 pasangan sebagai estimasi titik** (CatBoost-FINAL hanya
+0,001); pada CI 19.1b kualitas **tidak memuat 0 pada 12 dari 16 pasangan** (4 memuat
nol) — klaim "16 dari 16" adalah estimasi titik, bukan signifikansi.''')
cells[i].source = s

# ================= M7: shared bootstrap picks in 24.1 ====================
i = I(102)
s = src(i)
s = rep(s, '''_rng = np.random.RandomState(RANDOM_SEED)
_ug = np.unique(_grp); _pos = {g: np.where(_grp == g)[0] for g in _ug}
Yt = Y[test23_idx]; Pb = P_cache[best_by_prauc]['TEST']
out = []
for n in fitted_models:
    if n == best_by_prauc: continue
    Po = P_cache[n]['TEST']; d = []
    for _ in range(1000):
        pick = np.concatenate([_pos[g] for g in _rng.choice(_ug, len(_ug), replace=True)])
        d.append(macro_auc_ap(Yt[pick], Pb[pick])[1] - macro_auc_ap(Yt[pick], Po[pick])[1])''',
        '''_rng = np.random.RandomState(RANDOM_SEED)
_ug = np.unique(_grp); _pos = {g: np.where(_grp == g)[0] for g in _ug}
# M7: picks di-*pra-generate* dan DIPAKAI BERSAMA semua model, sehingga tiap baris
# pembanding memakai resample indeks yang sama (bootstrap benar-benar berpasangan),
# bukan rng berurutan yang berbeda per model.
_PICKS = [np.concatenate([_pos[g] for g in _rng.choice(_ug, len(_ug), replace=True)])
          for _ in range(1000)]
Yt = Y[test23_idx]; Pb = P_cache[best_by_prauc]['TEST']
out = []
for n in fitted_models:
    if n == best_by_prauc: continue
    Po = P_cache[n]['TEST']; d = []
    for pick in _PICKS:
        d.append(macro_auc_ap(Yt[pick], Pb[pick])[1] - macro_auc_ap(Yt[pick], Po[pick])[1])''')
cells[i].source = s
ast.parse(s)

# ================= M7: rng_miss comment in 43 ==========================
i = I(43)
s = src(i)
assert 'rng_miss = np.random.RandomState(RANDOM_SEED)' in s
s = s.replace('rng_miss = np.random.RandomState(RANDOM_SEED)',
              '# M7: bootstrap missingness ini per-baris (bukan paired antar fitur) -- CATATAN\n'
              '# deskriptif, bukan inferensi antar-fitur.\n'
              'rng_miss = np.random.RandomState(RANDOM_SEED)', 1)
cells[i].source = s

# ================= M8: coding-lag claim narrowed (Discussion RQ2) ========
i = I(127)
s = src(i)
s = rep(s, '— coding lag tidak menjelaskan pergeseran missingness ini.',
        '''— inilah **temuan spesifik 26.2**: pada insiden yang lebih matang missingness
fitur konflik tidak turun, jadi coding lag tidak menjelaskan *pergeseran
missingness* itu. Klaim yang lebih luas ("coding lag tidak menjelaskan
pergeseran" apa pun) **tidak dapat ditarik**: kontras antar-periode
(2514 → 221 → 23 → 7 hari) kompatibel dengan right-censoring maupun perubahan
proses — keduanya tidak terpisahkan tanpa `updated_at`; lihat Limitations.''')
cells[i].source = s

# ================= M9: Limitations row-drop + leakage precision ==========
i = I(128)
s = src(i)
s = rep(s, '''**Pemilihan baris tanpa tanggal bersifat selektif.** 92 baris tanpa `start_date` dibuang
karena tidak dapat ditempatkan dalam desain temporal. Komposisi labelnya berbeda nyata
dari baris yang dipertahankan (Hijacking with Misuse 67,7% vs 52,3%; Disruption 12,9% vs
44,1%) — pergeseran ini dilaporkan di sel desain split, bukan disembunyikan.''',
        '''**Pemilihan baris tanpa tanggal bersifat selektif.** 92 baris tanpa `start_date` dibuang
karena tidak dapat ditempatkan dalam desain temporal (3 baris lain dibuang karena target
tidak diketahui; total 93 — sesuai tabel sel desain split). Komposisi labelnya berbeda
nyata dari baris yang dipertahankan (Hijacking with Misuse 67,7% vs 52,3%; Disruption
12,9% vs 44,1%) — pergeseran ini dilaporkan di sel desain split, bukan disembunyikan.
Dampaknya **belum diuji** (mis. imputasi tahun dari `added_to_db` lalu ulangi hasil
utama); analisis sensitivitas itu diparkir (lihat Checklist), jadi ini batasan
eksplisit — bukan sekadar catatan.''')
s = rep(s, '''0 ditemukan (baik seluruh pasangan maupun dengan pembuangan stopwords), sehingga
kebocoran lewat nama insiden tidak terdeteksi.''',
        '''0 ditemukan (baik seluruh pasangan maupun dengan pembuangan stopwords). Ini
pencocokan **nama persis setelah normalisasi** — bukan fuzzy matching; kebocoran
lewat nama mirip (Jaccard/Levenshtein) atau klaster kampanye belum diperiksa
(fuzzy matching diparkir sesuai batasan analisis baru).''')
cells[i].source = s

# ================= validate =============================================
for i, c in enumerate(cells):
    if c.cell_type == 'code' and c.source.strip() and not c.source.lstrip().startswith('%'):
        ast.parse(c.source)
nbformat.write(nb, NB)
print('patch M56789 OK; cells =', len(cells))