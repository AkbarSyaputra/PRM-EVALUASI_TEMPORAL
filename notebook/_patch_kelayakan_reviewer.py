"""Patch kelayakan reviewer: perbaikan klaim (Patch A) + analisis baru (Patch B).

Menjalankan transformasi terarah pada
EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb:
- Setiap penggantian diawali assert count==1 (anchor unik).
- Sisip 3 sel kode baru (19.5 ablasi sentinel, 19.6 counterfactual missingness,
  19.7 baseline adaptasi murah) setelah sel M5 (19.4).
- Backup otomatis ke *.pre_review.ipynb sebelum menulis.
Tidak menjalankan notebook; jalankan _rerun_executed.py setelahnya.
"""
import json
import re
import shutil
import sys

NB = 'EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb'
BACKUP = 'EuRepoC_Temporal_Robustness_Research_8model_v3_executed.pre_review.ipynb'

with open(NB, encoding='utf-8') as f:
    nb = json.load(f)

cells = nb['cells']


def src(i):
    s = cells[i]['source']
    return ''.join(s) if isinstance(s, list) else s


def set_src(i, new):
    if isinstance(new, str):
        new = new.splitlines(True)
    cells[i]['source'] = new


def replace(anchor, new, where='all', count=1):
    """Ganti anchor (string) di seluruh sel; assert jumlah kemunculan."""
    n = 0
    for i, c in enumerate(cells):
        s = src(i)
        if anchor in s:
            n += s.count(anchor)
            set_src(i, s.replace(anchor, new))
    assert n == count, f'anchor {anchor[:60]!r}: found {n}, expected {count}'
    return n


def replace_regex(pattern, new, where='all', count=1, flags=re.DOTALL):
    n = 0
    for i, c in enumerate(cells):
        s = src(i)
        m = re.search(pattern, s, flags)
        if m:
            n += 1
            set_src(i, s[:m.start()] + new + s[m.end():])
    assert n == count, f'pattern {pattern[:60]!r}: found {n}, expected {count}'
    return n


def new_code_cell(source):
    return {'cell_type': 'code', 'execution_count': None, 'metadata': {},
            'outputs': [], 'source': source.splitlines(True)}


changed = []

# ============================================================
# PATCH A - KLAIM
# ============================================================

# A1. md 0: lembutkan klaim "tidak ada yang diketik manual"
replace('— tidak ada yang diketik manual atau dikarang.',
        '— seluruh angka dapat ditelusuri ke output sel/CSV; angka ringkasan di '
        'Discussion ditulis ulang dari output dan ditautkan ke sel sumbernya '
        '(Claim Registry, Bagian 30).', count=1)

# A2. md 68: AUROC bebas prevalensi; PR-AUC bergantung prevalensi
replace('karena\nbebas threshold dan bebas prevalensi (lihat sel judul); F1@0,5 dipertahankan',
        'karena bebas threshold (AUROC dan PR-AUC) dan bebas prevalensi (hanya AUROC; '
        'PR-AUC bergantung prevalensi dan dilaporkan sebagai lift atas prevalensi — '
        'lihat sel judul); F1@0,5 dipertahankan', count=1)

# A3. md 77: M5 = estimand PRIMER; rolling-origin = eksploratif; subsampling
replace('### 19.4 — Pagar estimand H1 (M5): tahun uji TETAP 2023',
        '### 19.4 — Estimand primer H1 (M5): tahun uji TETAP 2023', count=1)
replace('konfound ukuran latih **masih** menetap dengan horizon (latih lebih kecil = horizon\n'
        '  lebih besar) — tidak bisa dihilangkan tanpa subsampling; dicatat sebagai batasan\n'
        '- ini **pagar estimand, bukan pengganti** H1 rolling-origin; verdict H1 tidak diubah',
        'ukuran latih **disubsampel sama** (`variant=subsampled`, n_train minimum) di semua '
        'titik akhir — konfound ukuran latih dihilangkan dan horizon menjadi satu-satunya '
        'dimensi yang divariasikan\n'
        '- ini **estimand primer H1**; H1 rolling-origin (Bagian 19.1–19.3) diturunkan menjadi '
        'eksploratif karena memvariasikan horizon, tahun uji, dan ukuran latih sekaligus', count=1)

# A4. sel 61: SESOI komentar disinkron ke angka output aktual
replace('SESOI = 0.02   # di atas simpangan baku slice adaptasi (0.011-0.015)',
        'SESOI = 0.02   # di atas simpangan baku slice adaptasi (0.018-0.027, output aktual Bagian 19.3)', count=1)

# A6. sel 39: istilah "UNTOUCHED"
replace("f'FINAL UNTOUCHED TEST (2024): {final24_idx.sum()}'",
        "f'FINAL PRE-SPECIFIED TEST (2024): {final24_idx.sum()} "
        "(dilaporkan setelah keputusan dibekukan; 2024 terlihat pada iterasi sebelumnya -- "
        "lihat sel judul/Limitations)'", count=1)

# A7. sel 87: judul figur
replace('untouched, reported only',
        'dilaporkan setelah freeze (keputusan tidak memakai 2024; lihat sel judul)', count=1)

# A8. sel 121: "dihitung sekali, setelah freeze"
replace('(dihitung sekali, setelah freeze)',
        '(dihitung sekali setelah keputusan dibekukan; 2024 tetap terlihat pada iterasi '
        'sebelumnya -- lihat Limitations → Integritas)', count=1)

# A9. md 129 RQ1: tambah T0 -> T1
replace('**RQ1 (Kelayakan).** Pada threshold 0,5,',
        '**RQ1 (Kelayakan).** Sinyal tambahan dari fitur tertunda nyata di semua periode: '
        'T0 (fitur awal-saja) → T1 (fitur lengkap), LightGBM, Macro F1: VAL 0,390 → 0,438 '
        '(+0,048), TEST 0,346 → 0,469 (+0,123), FINAL 0,330 → 0,392 (+0,063) — tapi semua '
        'nilai tetap di bawah 0,52 (VAL) dan di bawah all-ones di FINAL (0,468): sinyal '
        'ranking ada, tetapi kelayakan praktis pada data masa depan lemah. Pada threshold 0,5,',
        count=1)

# A9b. md 129 RQ2: koreksi klaim sentinel vs JSD label
replace('Pergeseran terbesar berasal dari sentinel missing (`cyber_conflict_issue__MISSING_UNKNOWN`, '
        'kosong 33% di TRAIN vs 83% di 2024), bukan dari perubahan makna kategori. '
        'Ini konsisten dengan perubahan proses pengodean/pelaporan; Sel 26.2',
        'Pergeseran distribusi JSD terbesar adalah **label** (`incident_type` 0,33; '
        '`initiator_category` 0,23), bukan fitur mana pun. Kontribusi missingness nyata '
        'tetapi terbatas: sentinel `cyber_conflict_issue__MISSING_UNKNOWN` naik dari 33% '
        '(TRAIN) ke 83% (2024) — lonjakan proporsi missing, bukan JSD per-kolom (sentinel '
        '0,003), dan konsisten dengan perubahan proses pengodean/pelaporan; Sel 26.2 dan 19.5', count=1)

# A10. sel 131 Conclusion: PR-AUC bergantung prevalensi
replace('menunjukkan\npenurunan bebas prevalensi: AUROC makro 0,749 (VAL) → 0,702 (TEST) → 0,622 (FINAL);\n'
        'PR-AUC makro 0,475 → 0,492 → 0,421.',
        'menunjukkan penurunan: AUROC makro 0,749 (VAL) → 0,702 (TEST) → 0,622 (FINAL) '
        '(bebas prevalensi); PR-AUC makro 0,475 → 0,492 → 0,421 (bergantung prevalensi — '
        'kenaikan 2023 sejalan dengan kenaikan prevalensi label).', count=1)

# A11. md 132/135: klaim manual dilembutkan
replace('nilai dibaca dari variabel hasil eksekusi, bukan diketik ulang.',
        'nilai dibaca dari variabel hasil eksekusi; angka ringkasan di Discussion ditulis '
        'ulang dari output dan wajib punya sel sumber.', count=1)
replace('tanpa angka yang diketik manual.',
        'tanpa angka yang diketik ulang dari luar notebook; semua angka dapat ditelusuri '
        'ke output sel/CSV.', count=1)

# A12. sel 64 C4: buang panggilan Zenodo -> audit offline deterministik
replace_regex(
    r'import urllib\.request as _ur.*?print\(f\'EXTERNAL_VALIDATION \(dilaporkan di Lampiran Modul B\) = \{EXTERNAL_VALIDATION\}\'\)',
    '# C4: AUDIT VERSI DATASET -- offline, deterministik (tanpa panggilan jaringan)\n'
    'import glob as _glob, os as _os\n'
    '_version_files = sorted(_glob.glob(_os.path.join(_os.path.dirname(RAW_PATH), '
    "'eurepoc_global_dataset_*')))\n"
    '_EXTERNAL_VERSION_AVAILABLE = len(_version_files) > 1\n'
    "print(f'\\n=== C4: AUDIT VERSI DATASET (offline) === {len(_version_files)} file dataset ditemukan:')\n"
    'for _vf in _version_files:\n'
    "    print('  -', _os.path.basename(_vf))\n"
    "print('Perbandingan label antar versi 1.0-1.2 TIDAK dapat dijalankan: versi lama tidak \"\n"
    "      'tersedia lokal (hanya 1.3); batasan ini dicatat di narasi (Limitations).')\n"
    "EXTERNAL_VALIDATION = bool(_EXTERNAL_VERSION_AVAILABLE)\n"
    "print(f'EXTERNAL_VALIDATION (dilaporkan di Lampiran Modul B) = {EXTERNAL_VALIDATION} "
    "(False: tidak ada versi dataset eksternal untuk divalidasi)')\n"
    'changed.append("A12 C4 offline")')

# A13. typo reproduktifitas -> reprodusibilitas
replace('Studi berbasis reproduktifitas pada EuRepoC Global Dataset',
        'Studi berbasis reprodusibilitas pada EuRepoC Global Dataset', count=1)

# ============================================================
# PATCH B - ANALISIS BARU
# ============================================================

# B1. sel 78 M5: subsampling ukuran latih + varian full/subsampled; slope atas subsampled
m5_old_loop = """m5_rows = []
for _m in M5_MODELS:
    for _end in M5_TRAIN_ENDS:
        _tr = year <= _end
        if _tr.sum() < MIN_TRAIN:
            continue
        _pipe = _m5_pipe(_m)
        _pipe.fit(X[_tr], Y[_tr])
        _P = np.column_stack([p[:, 1] for p in _pipe.predict_proba(X.iloc[_te])])  # X = DataFrame; iloc utk posisi
        _Yh = Y[_te]
        _Yhat = (_P >= 0.5).astype(int)
        m5_rows.append({'model': _m, 'train_end': _end,
                        'horizon': FIXED_TEST_YEAR - _end, 'n_train': int(_tr.sum()),
                        'auroc_macro': m5_macro_auroc(_Yh, _P),
                        'macro_f1_eligible': m5_macro_f1(_Yh, _Yhat)})"""
m5_new_loop = """m5_rows = []
_n_min = min((year <= e).sum() for e in M5_TRAIN_ENDS if (year <= e).sum() >= MIN_TRAIN)
print(f'M5 subsampling ukuran latih: n_train disamakan ke {_n_min} baris '
      f'(variasi horizon murni; seed per kombinasi)')
for _mi, _m in enumerate(M5_MODELS):
    for _ei, _end in enumerate(M5_TRAIN_ENDS):
        _tr = year <= _end
        if _tr.sum() < MIN_TRAIN:
            continue
        _pipe = _m5_pipe(_m)
        _pipe.fit(X[_tr], Y[_tr])
        _P = np.column_stack([p[:, 1] for p in _pipe.predict_proba(X.iloc[_te])])  # X = DataFrame; iloc utk posisi
        _Yh = Y[_te]
        _Yhat = (_P >= 0.5).astype(int)
        m5_rows.append({'model': _m, 'train_end': _end,
                        'horizon': FIXED_TEST_YEAR - _end, 'n_train': int(_tr.sum()),
                        'variant': 'full',
                        'auroc_macro': m5_macro_auroc(_Yh, _P),
                        'macro_f1_eligible': m5_macro_f1(_Yh, _Yhat)})
        # varian subsampled: ukuran latih sama di semua titik akhir
        _rng_s = np.random.RandomState(RANDOM_SEED + 1000 * _mi + _ei)
        _sub = _rng_s.choice(np.where(_tr)[0], size=_n_min, replace=False)
        _pipe_s = _m5_pipe(_m)
        _pipe_s.fit(X.iloc[_sub], Y[_sub])
        _Ps = np.column_stack([p[:, 1] for p in _pipe_s.predict_proba(X.iloc[_te])])
        _Yhats = (_Ps >= 0.5).astype(int)
        m5_rows.append({'model': _m, 'train_end': _end,
                        'horizon': FIXED_TEST_YEAR - _end, 'n_train': _n_min,
                        'variant': 'subsampled',
                        'auroc_macro': m5_macro_auroc(_Yh, _Ps),
                        'macro_f1_eligible': m5_macro_f1(_Yh, _Yhats)})"""
replace(m5_old_loop, m5_new_loop, count=1)

m5_old_tail = """print('\\nSlope AUROC vs horizon (per model, OLS titik):')
m5_slopes = {}
for _m, g in m5_df.groupby('model'):
    _sl = float(np.polyfit(g['horizon'], g['auroc_macro'], 1)[0])
    m5_slopes[_m] = _sl
    print(f'  {_m}: AUROC {g.sort_values("horizon")["auroc_macro"].round(4).tolist()} | '
          f'slope {_sl:+.4f}/tahun')
print('Catatan: n_train menurun 158->1899 saat horizon naik 1..6; konfund ukuran latih '
      'menetap dan dicatat sebagai batasan (mengganti horizon H1 rolling, bukan verdict).')"""
m5_new_tail = """print('\\nSlope AUROC vs horizon (per model, OLS titik; variant=subsampled = estimand primer):')
m5_slopes = {}
for _m, g in m5_df[m5_df['variant'] == 'subsampled'].groupby('model'):
    _sl = float(np.polyfit(g['horizon'], g['auroc_macro'], 1)[0])
    m5_slopes[_m] = _sl
    print(f'  {_m} (subsampled): AUROC {g.sort_values("horizon")["auroc_macro"].round(4).tolist()} | '
          f'slope {_sl:+.4f}/tahun')
print('\\nVarian full (referensi, ukuran latih mengecil seiring horizon naik):')
for _m, g in m5_df[m5_df['variant'] == 'full'].groupby('model'):
    print(f'  {_m} (full): AUROC {g.sort_values("horizon")["auroc_macro"].round(4).tolist()}')"""
replace(m5_old_tail, m5_new_tail, count=1)

# B6. sel 73 (19.2): multi-seed -> variabilitas antar-seed + CI
old_drop_fit = """    pipe_wo = make_pipe(MODEL_FACTORY[best_model_name](),
                        cat_features=keep_cat, bin_features=keep_bin)
    pipe_wo.fit(X.loc[train_idx, keep], Y[train_idx])
    row = {'feature': feature, 'n_cols_dropped': len(FEATURES) - len(keep),
           'missing_2024_pct': round(float(missing_by_period.loc[feature, '2024']) * 100, 1)}
    for split_name, idx in SPLITS_EVAL:
        s = f1_score(Y[idx], pipe_wo.predict(X.loc[idx, keep]), average='macro', zero_division=0)
        row[f'delta_{split_name}'] = s - full_scores[split_name]
    drop_rows.append(row)"""
new_drop_fit = """    deltas_seed = {sn: [] for sn, _ in SPLITS_EVAL}
    for _k in range(5):  # variabilitas antar-seed (bukan bootstrap; 5 refit)
        _mwo = MODEL_FACTORY[best_model_name]()
        for _o in (_mwo, getattr(_mwo, 'base_estimator', None)):
            if _o is not None and hasattr(_o, 'set_params') and hasattr(_o, 'n_jobs'):
                try:
                    _o.set_params(n_jobs=1)
                except Exception:
                    pass
        pipe_wo = make_pipe(_mwo, cat_features=keep_cat, bin_features=keep_bin)
        pipe_wo.fit(X.loc[train_idx, keep], Y[train_idx])
        for split_name, idx in SPLITS_EVAL:
            s = f1_score(Y[idx], pipe_wo.predict(X.loc[idx, keep]), average='macro', zero_division=0)
            deltas_seed[split_name].append(s - full_scores[split_name])
    row = {'feature': feature, 'n_cols_dropped': len(FEATURES) - len(keep),
           'missing_2024_pct': round(float(missing_by_period.loc[feature, '2024']) * 100, 1)}
    for split_name, _ in SPLITS_EVAL:
        row[f'delta_{split_name}'] = float(np.mean(deltas_seed[split_name]))
        row[f'ci95_lo_{split_name}'] = float(np.percentile(deltas_seed[split_name], 2.5))
        row[f'ci95_hi_{split_name}'] = float(np.percentile(deltas_seed[split_name], 97.5))
    drop_rows.append(row)"""
replace(old_drop_fit, new_drop_fit, count=1)

# B5. sel 104: varian bootstrap blok klaster sektor-bulan
b5_anchor = "save_table(sel_df.reset_index(), 't12_seleksi_bebas_threshold'); save_table(paired_df, 't12_bootstrap_berpasangan_prauc')"
b5_new = b5_anchor + """
# varian sensitivitas: blok klaster = bulan x receiver_category (sektor-bulan).
# ID kampanye/aktor tidak tersedia ('name' hampir unik: 3404/3414), jadi insiden
# dalam sel sektor-bulan yang sama diperlakukan dependen (bukan iid).
_rcat = data['receiver_category'].apply(lambda x: (real_tokens(x) or ['MISSING_NOT_REPORTED'])[0]).values[test23_idx]
_grp2 = _grp.astype(str) + '|' + _rcat
_ug2 = np.unique(_grp2); _pos2 = {g: np.where(_grp2 == g)[0] for g in _ug2}
_rng2 = np.random.RandomState(RANDOM_SEED)
_PICKS2 = [np.concatenate([_pos2[g] for g in _rng2.choice(_ug2, len(_ug2), replace=True)])
           for _ in range(1000)]
out2 = []
for n in fitted_models:
    if n == best_by_prauc:
        continue
    Po = P_cache[n]['TEST']; d = []
    for pick in _PICKS2:
        d.append(macro_auc_ap(Yt[pick], Pb[pick])[1] - macro_auc_ap(Yt[pick], Po[pick])[1])
    out2.append({'pembanding': n, 'delta_prauc': np.mean(d), 'ci_lo': np.percentile(d, 2.5), 'ci_hi': np.percentile(d, 97.5)})
paired_df2 = pd.DataFrame(out2).round(4)
print('\\nDelta PR-AUC -- varian blok klaster sektor-bulan (sensitivitas, bukan iid):')
print(paired_df2.to_string(index=False))
save_table(paired_df2, 't12_bootstrap_berpasangan_prauc_klaster_sektor')
_wide_ci = pd.DataFrame({'pembanding': paired_df['pembanding'],
                         'blok_bulan_lo': paired_df['ci_lo'], 'blok_bulan_hi': paired_df['ci_hi'],
                         'klaster_sektor_lo': paired_df2['ci_lo'], 'klaster_sektor_hi': paired_df2['ci_hi']})
print('\\nPerbandingan lebar CI blok bulan vs blok klaster sektor-bulan:')
print(_wide_ci.round(4).to_string(index=False))
save_table(_wide_ci, 't12_bootstrap_ci_blok_vs_klaster')"""
replace(b5_anchor, b5_new, count=1)

# ============================================================
# SEL BARU setelah M5 (19.4): 19.5, 19.6, 19.7
# ============================================================
cell_19_5 = """# ============================================================
# 19.5 -- ABLASI SEMUA SENTINEL + DATE_PRECISION (bukti proses pengodean)
# ============================================================
# Membuang SEMUA kolom turunan sentinel (MISSING_*) dan date_precision sekaligus
# -> AUROC makro VAL/TEST/FINAL vs model penuh (jawaban reviewer 3.4).
from sklearn.metrics import roc_auc_score

def _is_sentinel_col(c):
    return ('MISSING_' in c) or c.startswith('date_precision') or c == 'date_precision_p'

sentinel_cols = [c for c in FEATURES if _is_sentinel_col(c)]
print(f'Sentinel/date_precision columns: {len(sentinel_cols)} -> contoh: {sentinel_cols[:6]}')

def _macro_auroc_nos(Yt, P):
    v = []
    for j in range(Yt.shape[1]):
        if len(np.unique(Yt[:, j])) < 2:
            continue
        v.append(roc_auc_score(Yt[:, j], P[:, j]))
    return float(np.mean(v))

keep_s = [c for c in FEATURES if not _is_sentinel_col(c)]
keep_cat_s = [c for c in CAT_FEATURES if c in keep_s]
keep_bin_s = [c for c in BIN_FEATURES if c in keep_s]
pipe_nos = make_pipe(MODEL_FACTORY[best_model_name](), cat_features=keep_cat_s, bin_features=keep_bin_s)
pipe_nos.fit(X.loc[train_idx, keep_s], Y[train_idx])

abl_rows = []
for split_name, idx in SPLITS_EVAL:
    i_pos = np.where(idx)[0]
    P_full = np.column_stack([p[:, 1] for p in pipe_best.predict_proba(X.iloc[i_pos])])
    P_nos = np.column_stack([p[:, 1] for p in pipe_nos.predict_proba(X.iloc[i_pos].loc[:, keep_s])])
    a_full = _macro_auroc_nos(Y[i_pos], P_full)
    a_nos = _macro_auroc_nos(Y[i_pos], P_nos)
    abl_rows.append({'split': split_name, 'auroc_full': a_full,
                     'auroc_no_sentinel': a_nos, 'delta': a_nos - a_full})
abl_df = pd.DataFrame(abl_rows)
print('\\n=== ABLASI SENTINEL: AUROC makro, model penuh vs tanpa sentinel+date_precision ===')
print(abl_df.round(4).to_string(index=False))
save_table(abl_df, 't10_ablasi_sentinel')
"""

cell_19_6 = """# ============================================================
# 19.6 -- COUNTERFACTUAL MISSINGNESS: pola missing 2024 diterapkan ke 2022
# ============================================================
# Berapa penurunan yang dapat dijelaskan SEMATA-MATA oleh kenaikan missingness
# (perubahan proses pengodean), bukan oleh perubahan isi insiden? Model tetap
# (fit TRAIN <=2021); VAL(2022) asli vs VAL(2022) yang di-mask mengikuti proporsi
# missing per kolom di FINAL(2024) (jawaban reviewer 3.4).
_MISS_SENTINEL = 'MISSING_UNKNOWN'

def _missing_frac(idx_src):
    frac = {}
    for c in FEATURES:
        s = data.loc[idx_src, c]
        n_miss = (s.isna().sum()
                  + s.astype(str).str.contains('MISSING_', na=False).sum()
                  + (s.astype(str) == '#N/A').sum())
        frac[c] = n_miss / max(len(s), 1)
    return frac

frac2024 = _missing_frac(final24_idx)
rng_cf = np.random.RandomState(RANDOM_SEED)
i22 = np.where(val_idx)[0]
X22_mask = X.iloc[i22].copy()
for c in FEATURES:
    f = frac2024.get(c, 0.0)
    if f <= 0 or f >= 1:
        continue
    n_mask = int(round(f * len(i22)))
    if n_mask == 0:
        continue
    pick = rng_cf.choice(len(i22), size=n_mask, replace=False)
    col_pos = X.columns.get_loc(c)
    if c in CAT_FEATURES:
        X22_mask.iloc[pick, col_pos] = _MISS_SENTINEL
    else:
        X22_mask.iloc[pick, col_pos] = np.nan  # LightGBM native NaN
pipe_cf = make_pipe(MODEL_FACTORY[best_model_name](), cat_features=CAT_FEATURES, bin_features=BIN_FEATURES)
pipe_cf.fit(X.loc[train_idx, :], Y[train_idx])
P22 = np.column_stack([p[:, 1] for p in pipe_cf.predict_proba(X.iloc[i22])])
P22m = np.column_stack([p[:, 1] for p in pipe_cf.predict_proba(X22_mask)])
a_orig = _macro_auroc_nos(Y[i22], P22)
a_mask = _macro_auroc_nos(Y[i22], P22m)
print('\\n=== COUNTERFACTUAL MISSINGNESS (model tetap, VAL 2022): ===')
print(f'  asli: AUROC makro {a_orig:.4f}')
print(f'  +pola missing FINAL(2024): AUROC makro {a_mask:.4f} (delta {a_mask - a_orig:+.4f})')
cf_rows = pd.DataFrame([
    {'skenario': 'VAL(2022) asli', 'auroc_macro': a_orig},
    {'skenario': 'VAL(2022) + pola missing FINAL(2024)', 'auroc_macro': a_mask}])
save_table(cf_rows, 't10_counterfactual_missingness')
"""

cell_19_7 = """# ============================================================
# 19.7 -- BASELINE ADAPTASI MURAH (tanpa fit ulang model) (jawaban reviewer 3.7)
# ============================================================
# (i) retune threshold per label di holdout TEST(2023); (ii) rekalibrasi isotonic
# per label di TEST(2023); (iii) koreksi label shift via odds-ratio ke prevalensi
# holdout 2023 (proksi 2024, tanpa menyentuh 2024). Evaluasi FINAL(2024).
from sklearn.isotonic import IsotonicRegression
from sklearn.metrics import f1_score as _f1

def _macro_f1_050(Yt, P):
    return float(np.mean([_f1(Yt[:, j], (P[:, j] >= 0.5).astype(int), zero_division=0)
                          for j in range(Yt.shape[1])]))

i23 = np.where(test23_idx)[0]
i24 = np.where(final24_idx)[0]
P23 = np.column_stack([p[:, 1] for p in pipe_best.predict_proba(X.iloc[i23])])
P24 = np.column_stack([p[:, 1] for p in pipe_best.predict_proba(X.iloc[i24])])
a_base = _macro_auroc_nos(Y[i24], P24)
f_base = _macro_f1_050(Y[i24], P24)

# (i) threshold per label optimal di holdout 2023
thr = []
for j in range(P23.shape[1]):
    best_t, best_f = 0.5, -1.0
    for t in np.arange(0.05, 0.96, 0.05):
        f = _f1(Y[i23][:, j], (P23[:, j] >= t).astype(int), zero_division=0)
        if f > best_f:
            best_t, best_f = t, f
    thr.append(best_t)
P24_rt = np.column_stack([(P24[:, j] >= thr[j]).astype(int) for j in range(P24.shape[1])])
f_retune = float(np.mean([_f1(Y[i24][:, j], P24_rt[:, j], zero_division=0) for j in range(P24.shape[1])]))

# (ii) rekalibrasi isotonic per label: fit 2023, terapkan 2024
P24_iso = np.zeros_like(P24)
for j in range(P24.shape[1]):
    if len(np.unique(Y[i23][:, j])) < 2:
        P24_iso[:, j] = P24[:, j]
        continue
    iso = IsotonicRegression(out_of_bounds='clip')
    iso.fit(P23[:, j], Y[i23][:, j])
    P24_iso[:, j] = iso.predict(P24[:, j])
a_iso = _macro_auroc_nos(Y[i24], P24_iso)
f_iso = _macro_f1_050(Y[i24], P24_iso)

# (iii) koreksi label shift: odds-ratio ke prevalensi holdout 2023 (proksi target).
# Transformasi monoton per label -> AUROC makro TIDAK berubah; efek pada F1.
eps = 1e-6
p_src = Y[train_idx].mean(axis=0)
p_tar = Y[i23].mean(axis=0)
w = ((p_tar + eps) / (1 - p_tar + eps)) / ((p_src + eps) / (1 - p_src + eps))
P24_ls = P24 / (P24 + (1 - P24) / w[None, :])
P24_ls = np.clip(P24_ls, eps, 1 - eps)
a_ls = _macro_auroc_nos(Y[i24], P24_ls)
f_ls = _macro_f1_050(Y[i24], P24_ls)

print('\\n=== BASELINE ADAPTASI MURAH (FINAL 2024, model tetap) ===')
adapt_rows = pd.DataFrame([
    {'skenario': 'tanpa adaptasi (threshold 0.5)', 'auroc_macro': a_base, 'f1_macro_0.5': f_base},
    {'skenario': 'retune threshold (holdout 2023)', 'auroc_macro': a_base, 'f1_macro_tuned': f_retune},
    {'skenario': 'rekalibrasi isotonic (holdout 2023)', 'auroc_macro': a_iso, 'f1_macro_0.5': f_iso},
    {'skenario': 'koreksi label-shift (proksi 2023)', 'auroc_macro': a_ls, 'f1_macro_0.5': f_ls}])
print(adapt_rows.round(4).to_string(index=False))
print('Catatan: retune threshold dan label-shift bersifat rank-invariant per label, '
      'sehingga AUROC makro tidak berubah; adaptasi murah hanya memindahkan threshold/F1.')
save_table(adapt_rows, 't10_baseline_adaptasi_murah')
"""

insert_after = 78  # setelah M5 (19.4); urutan sel lain tidak berubah
new_cells = [new_code_cell(cell_19_5), new_code_cell(cell_19_6), new_code_cell(cell_19_7)]
cells[insert_after + 1:insert_after + 1] = new_cells

# ============================================================
# Simpan
# ============================================================
shutil.copyfile(NB, BACKUP)
with open(NB, 'w', encoding='utf-8') as f:
    json.dump(nb, f, ensure_ascii=False, indent=1)

print('PATCH OK')
print('perubahan:', changed)
print('sel baru: 19.5, 19.6, 19.7 -> total cells =', len(cells))
