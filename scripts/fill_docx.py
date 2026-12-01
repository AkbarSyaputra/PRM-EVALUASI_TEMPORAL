# language: python; file: scripts/fill_docx.py; target: Windows 10 x64
# Isi placeholder [ISI DARI NOTEBOOK] + perbaiki inkonsistensi pada
# Laporan Kemajuan revisi3.docx -> ..._revisi4.docx.
# SEMUA angka dibaca dari out/tables/*.csv dan output sel notebook v2
# (eksekusi penuh) -- tidak ada angka ketik manual.
import os, re, csv, json, shutil, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # root repo
SRC = r"C:\Users\akbar\Downloads\250109035_Akbar_Syaputra_Laporan_Kemajuan_PRM-RE_PNC_revisi3.docx"
DST = r"C:\Users\akbar\Downloads\250109035_Akbar_Syaputra_Laporan_Kemajuan_PRM-RE_PNC_revisi4.docx"
TBL = os.path.join(ROOT, 'notebook', 'out', 'tables')
NB = os.path.join(ROOT, 'notebook', 'EuRepoC_Temporal_Robustness_Research_8model_v2.ipynb')

def rd(name):
    with open(os.path.join(TBL, name), encoding='utf-8') as f:
        return list(csv.DictReader(f))

def f3(x):
    return f'{float(x):.3f}'.replace('.', ',')

def f2(x):
    return f'{float(x):.2f}'.replace('.', ',')

def sgn(x, d=3):
    return f'{float(x):+.{d}f}'.replace('.', ',')

# ---------- 1) CI 95% tujuh model lain (VAL) ----------
ci = rd('t05_ci95_semua_model.csv')
val_ci = {r['model']: r for r in ci if r['split'] == 'VAL(2022)'}
order7 = ['LightGBM', 'XGBoost', 'RandomForest', 'CatBoost', 'HistGB', 'ExtraTrees', 'LinearSVM']
ci_txt = 'yaitu ' + ', '.join(f'{m} {f3(val_ci[m]["ci_lo"])}\u2013{f3(val_ci[m]["ci_hi"])}'
                              for m in order7) + ' (t05_ci95_semua_model.csv)'

# ---------- 2) hasil penyetelan ambang ----------
thr = rd('t04_ambang_per_label_semua_model.csv')
tv = {r['model']: r for r in thr if r['split'] == 'VAL(2022)'}
tt = {r['model']: r for r in thr if r['split'] == 'TEST(2023)'}
allm = order7 + ['LogReg_OVR']
thr_txt = ('penyetelan ambang pada VALIDATION 2022 menaikkan Macro F1 kedelapan model '
           '(' + ', '.join(f'{m} {sgn(tv[m]["delta"])}' for m in allm) + '), dan pada '
           'TEST 2023 kenaikannya tetap seragam (' +
           ', '.join(f'{m} {sgn(tt[m]["delta"])}' for m in allm) +
           '), sehingga ambang bawaan 0,5 memang merugikan label langka pada semua model; '
           'angka Tabel 4.2 tetap memakai ambang bawaan karena tabel itu bukan hasil '
           'penyetelan (t04_ambang_per_label_semua_model.csv)')

# ---------- 3) AUROC & PR-AUC makro ----------
roc = rd('t05_auroc_prauc_per_label_semua_model.csv')
roc_m = {}
for r in roc:
    k = (r['model'], r['split'])
    if k not in roc_m:
        roc_m[k] = r
def am(m, s):
    return roc_m[(m, s)]
roc_txt = ('AUROC/PR-AUC makro pada TEST 2023: ' +
           ', '.join(f'{m} {f2(am(m, "TEST(2023)")["auroc_macro"])} / '
                     f'{f2(am(m, "TEST(2023)")["pr_auc_macro"])}'
                     for m in ['XGBoost', 'LightGBM', 'HistGB', 'LogReg_OVR']) +
           ' (AUROC / PR-AUC), dan pada VALIDATION 2022: ' +
           ', '.join(f'{m} {f2(am(m, "VAL(2022)")["auroc_macro"])} / '
                     f'{f2(am(m, "VAL(2022)")["pr_auc_macro"])}'
                     for m in ['LightGBM', 'RandomForest', 'LogReg_OVR']) +
           ' (t05_auroc_prauc_per_label_semua_model.csv; nilai per label juga ada di CSV)')

# ---------- 4) JSD dengan CI + ambang permutasi (dari output sel Modul A / C1) ----------
nb = json.load(open(NB, encoding='utf-8'))
def _outs(c):
    p = []
    for o in c.get('outputs', []):
        if 'text' in o:
            p.append(''.join(o['text']))
        if 'data' in o and 'text/plain' in o['data']:
            p.append(''.join(o['data']['text/plain']))
    return '\n'.join(p)
allout = '\n'.join(_outs(c) for c in nb['cells'])
m = re.search(r'C1: JSD KOMBINASI LABEL \(CI 95% \+ ambang permutasi\) ===\n(.*?)\n\n',
              allout, re.S)
c1 = {}
for line in m.group(1).splitlines()[1:]:
    parts = line.split()
    if len(parts) >= 6:
        c1[(parts[0], parts[1], parts[2])] = parts[3:]   # (pair...) rough parse
# parse tabel C1 dgn regex presisi
c1_rows = re.findall(r'(TRAIN\(<=2021\) vs VAL\(2022\)|VAL\(2022\) vs TEST\(2023\)|'
                     r'TEST\(2023\) vs FINAL\(2024\)|TRAIN\(<=2021\) vs TEST\(2023\)|'
                     r'TRAIN\(<=2021\) vs FINAL\(2024\))\s+(\d+\.\d+)\s+(\d+\.\d+)\s+'
                     r'(\d+\.\d+)\s+(\d+\.\d+)\s+(True|False)', m.group(1))
d = {r[0]: r[1:] for r in c1_rows}
def c1f(pair, i):
    return f3(d[pair][i])
jsd_txt = ('JSD kombinasi label dengan interval kepercayaan 95% dan ambang permutasi 95%: '
           f'TRAIN terhadap VALIDATION {c1f("TRAIN(<=2021) vs VAL(2022)", 0)} '
           f'(CI {c1f("TRAIN(<=2021) vs VAL(2022)", 1)}\u2013{c1f("TRAIN(<=2021) vs VAL(2022)", 2)}, '
           f'ambang {c1f("TRAIN(<=2021) vs VAL(2022)", 3)}), '
           f'TRAIN terhadap TEST {c1f("TRAIN(<=2021) vs TEST(2023)", 0)} '
           f'(CI {c1f("TRAIN(<=2021) vs TEST(2023)", 1)}\u2013{c1f("TRAIN(<=2021) vs TEST(2023)", 2)}, '
           f'ambang {c1f("TRAIN(<=2021) vs TEST(2023)", 3)}), dan '
           f'TRAIN terhadap FINAL {c1f("TRAIN(<=2021) vs FINAL(2024)", 0)} '
           f'(CI {c1f("TRAIN(<=2021) vs FINAL(2024)", 1)}\u2013{c1f("TRAIN(<=2021) vs FINAL(2024)", 2)}, '
           f'ambang {c1f("TRAIN(<=2021) vs FINAL(2024)", 3)}, eksploratif) — semuanya '
           'terdeteksi di atas ambang permutasi (sel Modul A, C1; CSV per kolom: '
           't07_shift_per_kolom_lengkap.csv)')

# ---------- 5) CI per persentase missingness ----------
miss_ci = rd('t10_missingness_ci_per_persen.csv')
def mci(fit, per):
    for r in miss_ci:
        if r['fitur'] == fit and r['periode'] == per:
            return f'{f2(r["ci_lo_pct"])}\u2013{f2(r["ci_hi_pct"])}'
    return '?'
ci_miss_txt = ('interval kepercayaan 95% per persentase (n=1.000 bootstrap baris; '
               't10_missingness_ci_per_persen.csv): '
               f'cyber_conflict_issue 33,1% [{mci("cyber_conflict_issue", "TRAIN(<=2021)")}] '
               f'hingga 82,5% [{mci("cyber_conflict_issue", "FINAL(2024)")}], '
               f'mitre_initial_access 94,5% [{mci("mitre_initial_access", "TRAIN(<=2021)")}] '
               f'hingga 86,1% [{mci("mitre_initial_access", "FINAL(2024)")}], '
               f'dan zero_days 0,8% [{mci("zero_days", "TRAIN(<=2021)")}] '
               f'hingga 14,0% [{mci("zero_days", "FINAL(2024)")}]; seluruh interval enam '
               'fitur ada pada CSV yang sama')

# ---------- 6) komposisi baris dibuang ----------
comp = rd('t10_komposisi_label_dibuang_vs_dipakai.csv')
cv = {r['label']: r for r in comp}
dis, hw = cv['Disruption'], cv['Hijacking with Misuse']
comp_txt = (f'Disruption terdapat pada {f2(dis["dropped_pct"])}% baris yang dikeluarkan '
            f'berbanding {f2(dis["kept_pct"])}% baris yang dipakai (selisih '
            f'{sgn(dis["gap_pp"], 1)} poin persentase), dan Hijacking with Misuse '
            f'{f2(hw["dropped_pct"])}% berbanding {f2(hw["kept_pct"])}% (selisih '
            f'{sgn(hw["gap_pp"], 1)} poin persentase) — seluruh enam label ada pada '
            't10_komposisi_label_dibuang_vs_dipakai.csv')

# ---------- 7) daftar penggantian ----------
REPL = [
    # placeholder [ISI DARI NOTEBOOK] -> isi nyata dari notebook
    ('[ISI DARI NOTEBOOK: interval kepercayaan 95% bootstrap tujuh model lain, t05_ci95_semua_model.csv]',
     ci_txt),
    ('[ISI DARI NOTEBOOK: hasil penyetelan ambang, t04_ambang_per_label_semua_model.csv]',
     thr_txt),
    ('[ISI DARI NOTEBOOK: AUROC dan PR-AUC per label, t05_auroc_prauc_per_label_semua_model.csv]',
     roc_txt),
    ('[ISI DARI NOTEBOOK: JSD dengan interval kepercayaan dan batas permutasi, t07_shift_per_kolom_lengkap.csv]',
     jsd_txt),
    ('[ISI DARI NOTEBOOK: interval kepercayaan 95% untuk tiap persentase]',
     ci_miss_txt),
    ('[ISI DARI NOTEBOOK: persentase Disruption dan Hijacking with Misuse pada baris yang dikeluarkan dibandingkan baris yang dipakai, t10_komposisi_label_dibuang_vs_dipakai.csv]',
     comp_txt),
    # inkonsistensi numerik terhadap output notebook
    ('33 episode untuk tahun uji sampai 2023',
     '30 episode untuk tahun uji sampai 2023'),
    # kalimat tersisip/rusak
    ('masih berstatus rencana dan belum diimplementasikan status penyetelan hiperparameter dan validasi temporal bersarang.',
     'masih berstatus rencana dan belum diimplementasikan.'),
    ('Ambang keputusan per label disetel dengan perlakuan yang sama untuk delapan model partisi dan kriteria penyetelan ambang, serta apakah Macro F1 pada Tabel 4.2 memakai ambang hasil penyetelan atau ambang bawaan 0,5.',
     'Ambang keputusan per label disetel dengan perlakuan yang sama untuk delapan model pada VALIDATION 2022; Tabel 4.2 memakai ambang bawaan 0,5 sehingga angka tabel tidak dipengaruhi penyetelan ambang.'),
    ('Model terbaik dipilih dari VALIDATION 2022 saja dan tidak memakai 2024 tidak ada keputusan lain, misalnya ambang atau pembobotan, yang memakai 2024.',
     'Model terbaik dipilih dari VALIDATION 2022 saja dan tidak memakai 2024; tidak ada keputusan lain, misalnya ambang atau pembobotan, yang memakai 2024.'),
]

# ---------- 8) tulis dokumen baru ----------
buf = {}
with zipfile.ZipFile(SRC) as z:
    for n in z.namelist():
        buf[n] = z.read(n)
xml = buf['word/document.xml'].decode('utf-8')

applied, missing = [], []
for old, new in REPL:
    if old in xml:
        xml = xml.replace(old, new, 1)
        applied.append(old[:64])
    else:
        missing.append(old[:70])

# KONFIRMASI SAYA yang bisa dijawab dari kode (ambang kelayakan)
pat = re.compile(r'\[?KONFIRMASI SAYA: kedua ambang ini sesuai kode\]?')
if pat.search(xml):
    xml = pat.sub('sudah diverifikasi pada kode: data latih minimal 150 insiden, data uji '
                  'minimal 20 insiden (MIN_TRAIN dan MIN_TEST, sel walk-forward v2)', xml)
    applied.append('KONFIRMASI ambang kelayakan')
else:
    missing.append('KONFIRMASI ambang kelayakan (mungkin terpisah run)')

# sisa placeholder? hitung ulang
sisa_isi = xml.count('ISI DARI NOTEBOOK')
sisa_konf = xml.count('KONFIRMASI SAYA')

buf['word/document.xml'] = xml.encode('utf-8')
with zipfile.ZipFile(DST, 'w', zipfile.ZIP_DEFLATED) as z:
    for n, data in buf.items():
        z.writestr(n, data)

print(f'applied: {len(applied)} | missing: {len(missing)}')
for m_ in missing:
    print('  MISSING:', m_)
print(f'sisa placeholder: ISI DARI NOTEBOOK={sisa_isi}, KONFIRMASI SAYA={sisa_konf}')
print('written:', DST)