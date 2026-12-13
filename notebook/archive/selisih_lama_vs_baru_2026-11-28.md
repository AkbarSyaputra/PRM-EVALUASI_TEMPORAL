# Selisih angka lama (v1) vs baru (v2)

| aspek | lama (v1) | baru (v2) | penyebab |
|---|---|---|---|
| Roster model | ['LogReg_OVR', 'RandomForest', 'ExtraTrees', 'HistGB', 'XGBoost', 'LightGBM', 'CatBoost', 'Chain_LogReg'] | ['LogReg_OVR', 'RandomForest', 'ExtraTrees', 'HistGB', 'XGBoost', 'LightGBM', 'CatBoost', 'LinearSVM'] | Task 3: Chain_LogReg -> LinearSVM |
| Jumlah fitur T0 | 41 | 54 | Task 2: prefix bug (region & source terbuang) |
| Model terbaik VAL(2022) | LogReg_OVR (macro lama diketik di sel) | LogReg_OVR | Task 3+4: bobot setara + roster 8 |
| Lipatan walk-forward lolos aturan | 13/13 (tanpa aturan >=10 positif) | 2/24 | Task 6: kelayakan lipatan |
| n episodes (inferensi H1) | 33 | 30 | Task 6: episode dibatasi test_year<=2023 |
| Pasangan periode shift | 4 | 5 | Task 7: + TRAIN vs TEST(2023) |
| H2 (rho/p_perm/CI/verdict) | n=12 rho=0.6154 p_perm=0.0376 supported=True | n=12 rho=0.5035 p_perm=0.1023 supported=False | Task 6: H2 memakai varian eligible (fold utama tinggal 2) |
