# language: python, file: _patch_m2.py, runtime: Python 3.11, platform: Windows x64
# M4: T9 per-model same-model deltas (3 models x 30 seeds) + registry rows.
# M2: prose synced to best_model_name (LightGBM) with explicit selection criterion
#     + forking-paths disclosure; Bagian 25 labeled as separate sensitivity run.
# Markdown + code edits only. Does NOT execute the notebook.
import nbformat, ast

NB = 'EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb'
nb = nbformat.read(NB, as_version=4)
cells = nb.cells
def src(i): return cells[i].source
def rep(s_, a, b):
    assert a in s_, f'target missing: {a[:70]!r}'
    return s_.replace(a, b, 1)

# ---- anchors -------------------------------------------------------------
assert '## 25. Sensitivity Analyses' in src(109)
assert '30 SEED SPLIT ACAK 80/20' in src(58)
assert "('T9', 'Selisih acak - temporal VAL'" in src(131)
assert '**RQ1 (Kelayakan).**' in src(127)
assert src(129).startswith('## 29. Conclusion')

# ===================== M4: cell 58 extended ==============================
s = src(58)
s = rep(s,
        '# 30 SEED SPLIT ACAK 80/20 (LogReg) vs TEMPORAL VAL',
        '# 30 SEED SPLIT ACAK 80/20 vs TEMPORAL VAL (per model -- M4)')
old_tail = """print(f'Selisih (acak - temporal) = {rand_mean - temporal_row["macro_f1"]:+.4f}')
print('CATATAN KRITIS: split acak mencakup SEMUA tahun (termasuk 2023 & 2024) di fold '
      'ujinya -> kebocoran waktu; skor acak bukan estimasi generalisasi temporal, hanya '
      'penanda besarnya keuntungan yang diberi pembagian acak.')"""
assert old_tail in s, 'ekor sel 58 tidak ditemukan'
s = rep(s, old_tail, old_tail + '''

# --- PERBAIKAN M4: selisih pada MODEL YANG SAMA ---------------------------
# Baris campur-model di atas (LogReg acak vs {best_model_name} temporal) = artefak
# perbandingan lama: menyalahkan "penalti temporal" untuk selisih antar-model.
# Ukuran yang benar: random 80/20 dan temporal VAL dihitung pada model yang sama.
T9_MODELS = sorted({'LogReg_OVR', best_model_name, 'XGBoost'} & set(MODEL_FACTORY))
_t9_rows = []
for _m in T9_MODELS:
    _scores = []
    for _seed in range(N_RANDOM_SEEDS):
        Xr_tr, Xr_te, Yr_tr, Yr_te = train_test_split(X, Y, test_size=0.2,
                                                       random_state=_seed)
        _pipe = make_pipe(MODEL_FACTORY[_m]())
        _pipe.fit(Xr_tr, Yr_tr)
        _scores.append(f1_score(Yr_te, _pipe.predict(Xr_te),
                                average='macro', zero_division=0))
    _scores = np.array(_scores)
    _tmp = ci_all_df[(ci_all_df['model'] == _m)
                     & (ci_all_df['split'] == 'VAL(2022)')].iloc[0]
    _t9_rows.append({'model': _m,
                     'acak_8020_rata2': float(_scores.mean()),
                     'acak_ci_lo': float(np.percentile(_scores, 2.5)),
                     'acak_ci_hi': float(np.percentile(_scores, 97.5)),
                     'temporal_VAL': float(_tmp['macro_f1']),
                     'selisih_acak_minus_temporal':
                         float(_scores.mean() - _tmp['macro_f1'])})
t9_same_df = pd.DataFrame(_t9_rows)
save_table(t9_same_df, 't09_acak_vs_temporal_sama_model')
print('\\n=== M4: ACAK 80/20 (30 seed) vs TEMPORAL VAL, MODEL SAMA ===')
print(t9_same_df.round(4).to_string(index=False))
print('Catatan: split acak mencakup SEMUA tahun (termasuk 2023 & 2024) di fold uji -> '
      'kebocoran waktu; angka acak tetap penanda besaran keuntungan pembagian acak, '
      'bukan estimasi generalisasi temporal. Klaim penalti temporal memakai kolom '
      'selisih_acak_minus_temporal (model sama), bukan baris campur-model.')''')
cells[58].source = s
ast.parse(s)

# ===================== M4: registry rows in 131 ==========================
s = src(131)
s = rep(s,
        "('T9', 'Selisih acak - temporal VAL', round(rand_mean - float(temporal_row['macro_f1']), 4)),",
        """('T9', 'Selisih acak - temporal [CAMPUR MODEL: LogReg acak vs terpilih -- jangan dikutip]', round(rand_mean - float(temporal_row['macro_f1']), 4)),
    ('T9', 'Selisih acak - temporal, MODEL SAMA (LogReg)', round(float(t9_same_df.loc[t9_same_df['model'] == 'LogReg_OVR', 'selisih_acak_minus_temporal'].iloc[0]), 4)),
    ('T9', 'Selisih acak - temporal, MODEL SAMA (terpilih/best_model_name)', round(float(t9_same_df.loc[t9_same_df['model'] == best_model_name, 'selisih_acak_minus_temporal'].iloc[0]), 4)),
    ('T9', 'Selisih acak - temporal, MODEL SAMA (XGBoost)', round(float(t9_same_df.loc[t9_same_df['model'] == 'XGBoost', 'selisih_acak_minus_temporal'].iloc[0]), 4)),""")
cells[131].source = s
ast.parse(s)

# ===================== M2: md 109 Bagian 25 ==============================
s = src(109)
s = rep(s,
        """Empat pengecekan, semuanya memakai LogReg (arsitektur yang dipilih sebagai terbaik di
Bagian 16) kecuali disebutkan lain:""",
        """Empat pengecekan. **Model di Bagian 25 adalah `LogReg_OVR`** — dipilih sebagai
arsitektur sensitivitas yang ditetapkan **terpisah** dari `best_model_name`
(Bagian 16/24.1 memilih `LightGBM` lewat PR-AUC bebas-threshold di VAL). LogReg
dipakai di sini karena ia pemenang F1@0,5 dan deterministik, sehingga angka
sensitivitas mudah direproduksi; ini **bukan** mengklaim LogReg sebagai model
utama:""")
cells[109].source = s

# ===================== M2: RQ1 disclosure in 127 =========================
s = src(127)
old = ('Seleksi bebas-threshold (Bagian 24.1) memilih **LightGBM** (PR-AUC makro VAL 0,475); '
       'pada TEST(2023) PR-AUC LightGBM melampaui LogReg sebesar +0,027 (CI [0,000; 0,056]), '
       'dan versus XGBoost/HistGB tidak berbeda signifikan.')
assert old in s, 'ekor RQ1 tidak ditemukan'
s = rep(s, old, old + '''
**Kriteria seleksi eksplisit (deklarasi forking paths).** Model utama =
`LightGBM`, dipilih **hanya** dari PR-AUC makro VAL(2022) (0,4746; bebas threshold;
tanpa memakai TEST/FINAL). Nilai 2024 memang terlihat pada iterasi sebelumnya
(Limitations → "Integritas evaluasi"), jadi kriteria ini ditulis ulang secara
eksplisit dan diverifikasi oleh assert di Bagian 24.1 pada setiap run. Selisih
teratas **tidak bermakna** (TEST 2023, bootstrap berpasangan blok bulan, `t12_bootstrap_berpasangan_prauc.csv`):
LightGBM − XGBoost −0,003 [−0,017; 0,014]; − HistGB +0,006 [−0,006; 0,019]; − CatBoost
+0,018 [−0,002; 0,039]; − LogReg +0,027 [+0,000; +0,056]. Karena itu **tidak ada model
yang terbukti terbaik** — "model terpilih" = pemenang argmax pada satu metrik seleksi,
bukan pemenang signifikan. Analisis kunci (dekomposisi, adaptasi, walk-forward) memakai
`best_model_name`; Bagian 25 memakai `LogReg_OVR` terpisah sebagai sensitivitas.''')
cells[127].source = s

# ===================== M2: Conclusion lead (129) =========================
s = src(129)
old = """Klasifikasi multi-label `incident_type` dari fitur early/conditionally-available EuRepoC
menghasilkan sinyal yang nyata tetapi modest: Macro F1 0,519 (LogReg, VAL 2022) vs 0,076
baseline prevalensi, namun hanya sedikit di atas (TEST) atau di bawah (FINAL) tebakan
all-ones, dan peringkat model sensitif terhadap threshold."""
new = """Klasifikasi multi-label `incident_type` dari fitur early/conditionally-available EuRepoC
menghasilkan sinyal yang nyata tetapi modest. Model terpilih (`LightGBM`, seleksi PR-AUC
VAL; tidak ada model yang terbukti terbaik — selisih teratas CI memuat 0) menunjukkan
penurunan bebas prevalensi: AUROC makro 0,749 (VAL) → 0,702 (TEST) → 0,622 (FINAL);
PR-AUC makro 0,475 → 0,492 → 0,421. Pada F1@0,5: Macro F1 terbaik VAL 0,519
(`LogReg_OVR`) vs baseline prevalensi 0,076, tetapi di FINAL(2024) **semua** model
berada di bawah tebakan all-ones (0,468) — sinyal ranking ada, kemenangan F1@0,5 di
2024 tidak ada."""
assert old in s, 'pembuka Conclusion tidak ditemukan'
s = rep(s, old, new)
s = rep(s,
        """adaptasi dengan sedikit data terbaru memulihkan sebagian performa, tetapi urutan
kronologis tidak terbukti dan recency-weighting tidak lagi mengungguli retraining biasa
pada kontrol holdout (delta mendekati nol, CI memuat 0).""",
        """adaptasi dengan menambah data 2023 membantu mulai fraksi ~5% (minimum 50 undian
acak di atas tanpa adaptasi), tetapi urutan awal-2023 tidak terbukti mengungguli acak
(aturan pre-registered: 1/3 fraksi), kontribusi spesifik urutan kecil (~+0,006 dari
+0,0794 FINAL), dan recency-weighting tidak mengungguli retraining biasa pada kontrol
holdout (delta mendekati nol, CI memuat 0).""")
cells[129].source = s

# ---- validate ------------------------------------------------------------
for i, c in enumerate(cells):
    if c.cell_type == 'code' and c.source.strip() and not c.source.lstrip().startswith('%'):
        ast.parse(c.source)
nbformat.write(nb, NB)
print('patch M2/M4 OK; cells =', len(cells))