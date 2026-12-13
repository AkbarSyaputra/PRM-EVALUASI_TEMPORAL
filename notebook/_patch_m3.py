# language: python, file: _patch_m3.py, runtime: Python 3.11, platform: Windows x64
# M3: metric transition (Bagian 19), Wilcoxon -> pure descriptive labels,
#     all-ones baseline line in final figure, stale "sisa 2023" in sel 0.
# Markdown + light code edits. Does NOT execute the notebook.
import nbformat, ast

NB = 'EuRepoC_Temporal_Robustness_Research_8model_v3_executed.ipynb'
nb = nbformat.read(NB, as_version=4)
cells = nb.cells
def src(i): return cells[i].source
def rep(s_, a, b):
    assert a in s_, f'target missing: {a[:70]!r}'
    return s_.replace(a, b, 1)

# ---- 1. sel 0: stale adaptation design references -------------------------
s = src(0)
s = rep(s, 'pemilihan strategi/fraksi adaptasi (sisa 2023)',
           'pemilihan strategi/fraksi adaptasi (holdout seragam 40% terakhir 2023)')
s = rep(s, '''  - Bagian 20: skor adaptasi FINAL(2024) dicetak sebagai pelaporan; pemilihan strategi
    dari sisa 2023''',
           '''  - Bagian 20: skor adaptasi FINAL(2024) dicetak sebagai pelaporan; pemilihan strategi
    dari holdout seragam 40% terakhir 2023 (tidak pernah masuk slice mana pun)''')
cells[0].source = s

# ---- 2. sel 68: metric transition ------------------------------------------
s = src(68)
s = rep(s, 'Macro F1\nadalah metrik robustness utama sesuai brief.',
           '''**Pernyataan transisi metrik.** Brief lama menetapkan Macro F1 sebagai metrik
robustness utama, dan karena itu satuan dekomposisi drop (Bagian 19.1) tetap
**selisih Macro F1** — di situ satu-satunya cara melihat masking. Naskah ini
memindah klaim utama (seleksi model, RQ1, RQ3) ke **AUROC/PR-AUC makro** karena
bebas threshold dan bebas prevalensi (lihat sel judul); F1@0,5 dipertahankan
sebagai pendamping dan sebagai satuan dekomposisi, dengan asumsi label shift
disebut eksplisit (Bagian 19.1b).''')
cells[68].source = s

# ---- 3. sel 99: Wilcoxon -> descriptive label in prints --------------------
s = src(99)
s = rep(s, "# WILCOXON: MODEL TERBAIK vs 7 MODEL LAIN, LIPATAN LOLOS + HOLM",
           "# PERBANDINGAN DESKRIPTIF ANTAR-LIPATAN (Wilcoxon signed-rank + Holm)")
s = rep(s, "print(f'\\n=== WILCOXON [{tag}]: {best} vs 7 MODEL LAIN | n lipatan={len(common)} ===')",
           "print(f'\\n=== DESKRIPTIF (Wilcoxon antar-lipatan, BUKAN INFERENSI) [{tag}]: "
           "{best} vs 7 MODEL LAIN | n lipatan={len(common)} ===')")
cells[99].source = s
ast.parse(s)

# ---- 4. sel 100: md interpretation -----------------------------------------
s = src(100)
s = rep(s, '''**Interpretasi.** Tabel Wilcoxon kini memuat model terbaik vs 7 pembanding pada
lipatan yang lolos aturan kelayakan, dengan koreksi Holm; p minimum yang mungkin
(2/2^n) dicetak sebagai plafon resolusi.''',
           '''**Interpretasi.** Tabel perbandingan antar-lipatan (uji Wilcoxon signed-rank +
koreksi Holm) memuat model terbaik vs 7 pembanding pada lipatan yang lolos aturan
kelayakan; p minimum yang mungkin (2/2^n) dicetak sebagai plafon resolusi.
Statistik ini **deskriptif murni** — tidak dipakai menyimpulkan signifikansi
(melabeli hasil positif apa adanya juga bukan inferensi).''')
cells[100].source = s

# ---- 5. sel 131: registry row label ---------------------------------------
s = src(131)
s = rep(s, "('T6', 'Wilcoxon Holm: jumlah pembanding signifikan (0.05)',",
           "('T6', 'Deskriptif (Wilcoxon antar-lipatan): jumlah pembanding signifikan (0.05) -- JANGAN DITAFSIRKAN INFERENSIAL',")
cells[131].source = s
ast.parse(s)

# ---- 6. sel 117: all-ones baseline line on final figure -------------------
s = src(117)
old = """ax.axhline(final_summary['macro_f1'].max(), color=JOURNAL_COLORS[3],
           linestyle='--', linewidth=1.0, alpha=0.8, label='best model')"""
new = """ax.axhline(final_summary['macro_f1'].max(), color=JOURNAL_COLORS[3],
           linestyle='--', linewidth=1.0, alpha=0.8, label='best model')
# baseline all-ones (B-1): tebakan konstan semua-positif -- selalu ditampilkan
# di setiap figur performa agar "kalah dari baseline" terlihat, bukan tersembunyi.
ax.axhline(float(ALL_ONES_REF['FINAL(2024)']), color=JOURNAL_COLORS[1],
           linestyle=':', linewidth=1.2, alpha=0.9,
           label=f'all-ones baseline ({float(ALL_ONES_REF[\"FINAL(2024)\"]):.3f})')"""
assert old in s, 'axhline best-model tidak ditemukan'
s = s.replace(old, new, 1)
cells[117].source = s
ast.parse(s)

# ---- validate --------------------------------------------------------------
for i, c in enumerate(cells):
    if c.cell_type == 'code' and c.source.strip() and not c.source.lstrip().startswith('%'):
        ast.parse(c.source)
nbformat.write(nb, NB)
print('patch M3 OK; cells =', len(cells))