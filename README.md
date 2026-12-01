# csv.analytics · Dashboard Online Retail II (Kelompok 3)

Dashboard ini adalah *remake* dari pitch deck Kelompok 3 Teknologi Big Data
(TRPL Sekolah Vokasi IPB, 2026): Dika Aprilio Wibowo, Yulian Adiprana,
Hesa Raya Untara, dan Andi Afgan Anshar. Isinya mengikuti deck *“CSV · Online
Retail II — Pitch Deck”* (16 slide, Figma) dengan gaya visual yang sama:
biru `#1E5BD8`, font Manrope, dan panel biru muda.

## Isi repo

| Folder | Isi |
|---|---|
| `site/` | Dashboard statis: `index.html` + Apache ECharts. Tidak perlu build. |
| `site/data/deck.json` | Angka yang **tercetak** di deck, per slide (sumber tunggal untuk kedua versi). |
| `site/data/deck.js` | Dibuat otomatis dari `deck.json` oleh `scripts/build_deck_js.py`. Jangan diedit langsung. |
| `streamlit_app.py`, `views/`, `dashboard/` | Versi Streamlit: dashboard umum dengan sidebar, filter, KPI, grafik, dan tabel. |
| `dashboard/explore.json` | Data filter Periode × Negara, dihitung ulang dari file UCI (dibuat oleh `scripts/build_data.py`). |
| `tests/` | Smoke test versi Streamlit (KPI, filter, semua halaman, simulator). |
| `site/data/recomputed.js` | Hasil olah ulang file UCI (dibuat oleh `scripts/build_data.py`). |
| `scripts/` | Pengolahan ulang data dengan pandas, plus `verify.py` sebagai tes. |
| `notebooks/` | Notebook Jupyter (PySpark) yang menghitung ulang seluruh dashboard dari file UCI, lengkap dengan output. |
| `data/` | Dataset mentah dan cache. **Tidak di-commit** (lihat `.gitignore`). |

## Menjalankan dashboard

Semua data sudah ada di file `.js`, jadi dashboard jalan tanpa internet dan tanpa Python:

```bash
cd site && python3 -m http.server 8763 --bind 127.0.0.1
```

Lalu buka <http://localhost:8763>. Membuka `site/index.html` langsung di browser juga bisa.

## Menjalankan versi Streamlit

Versi ini memakai tata letak dashboard umum (seperti Looker Studio atau Metabase), bukan gaya slide deck:

- **Sidebar:** lima halaman (Ringkasan, Produk & Musim, Pelanggan, Prediksi & Rekomendasi, Cek data)
  dan dua filter: **Periode** (Tahun-1, Tahun-2, Keduanya) dan **Negara** (semua, Inggris, luar Inggris,
  atau satu dari sepuluh negara terbesar lainnya).
- **Tiap halaman:** baris KPI dengan perubahan terhadap Tahun-1, grid grafik, dan tabel yang bisa diurutkan
  (klik judul kolom). Saat Tahun-2 dipilih, grafik waktu menggambar Tahun-1 sebagai garis atau batang abu-abu di belakangnya.
- **Sumber angka:** setiap panel menulis sumbernya dan apakah ikut filter. Angka dari data UCI ikut filter;
  hasil model dari deck (forecast, churn, CLV, stok, kampanye) tidak ikut filter dan diberi catatan.

Angka filter dihitung ulang dari file UCI oleh `scripts/build_data.py` ke `dashboard/explore.json`;
angka deck dibaca dari `site/data/deck.json`. Grafiknya memakai Plotly.

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/streamlit run streamlit_app.py
```

Lalu buka <http://localhost:8501>. Kodenya: `streamlit_app.py` (navigasi dan filter), `views/` (satu file per halaman),
dan `dashboard/` (`data.py` memuat data, `context.py` filter, `ui.py` panel dan KPI, `charts.py` grafik, `fmt.py` format angka).
Catatan produk ada di `PRODUCT.md`; arah desain dan aturan visual di `.impeccable/` dan `DESIGN.md`.

## Deploy publik: https://k3-streamlit.aldio.dev

Versi Streamlit berjalan di server Evergarden OCI dan dibuka ke publik lewat Cloudflare Tunnel (tanpa login Cloudflare Access).

| Bagian | Nilai |
|---|---|
| Checkout | `~/deploy/k3-dashboard` (checkout terpisah dengan `.venv` sendiri; jangan deploy dari checkout pengembangan) |
| Service | `k3-dashboard.service` (systemd, `127.0.0.1:8503`, `Restart=always`, hardening sama dengan `klp4-dashboard.service`) |
| Tunnel | "Evergarden OCI" `daa144e2-1a80-4c82-a2b3-993b3c365f44`, aturan ingress `k3-streamlit.aldio.dev → http://127.0.0.1:8503` tepat di atas catch-all `http_status:404` |
| DNS | zona `aldio.dev`: CNAME `k3-streamlit` → `daa144e2-1a80-4c82-a2b3-993b3c365f44.cfargotunnel.com` (proxied) |

Aplikasi hanya membaca file yang di-commit (`site/data/`, `dashboard/explore.json`, font Manrope). Dataset mentah dan `.env` tidak dibutuhkan.

### Deploy ulang dari `main` (setelah PR di-merge)

```bash
cd ~/deploy/k3-dashboard
git fetch origin
git checkout --detach origin/main
.venv/bin/pip install -r requirements.txt
.venv/bin/python -I tests/smoke_streamlit.py
sudo systemctl restart k3-dashboard
curl -s http://127.0.0.1:8503/_stcore/health   # harus "ok"
```

Cek status dan log: `systemctl status k3-dashboard` dan `journalctl -u k3-dashboard -f`.

### Mematikan

- Sementara: `sudo systemctl stop k3-dashboard` (situs lalu menjawab 502 dari Cloudflare; nyalakan lagi dengan `sudo systemctl start k3-dashboard`).
- Permanen:
  1. `sudo systemctl disable --now k3-dashboard && sudo rm /etc/systemd/system/k3-dashboard.service && sudo systemctl daemon-reload`
  2. Hapus aturan ingress `k3-streamlit.aldio.dev` dari tunnel: ambil konfigurasi dengan `cf tunnels config get <tunnel-id>`, hapus hanya aturan itu, lalu kirim kembali dengan `cf tunnels config update <tunnel-id> --body '<json>'` (set `CLOUDFLARE_ACCOUNT_ID` ke akun Evergarden). Aturan lain jangan diubah.
  3. Hapus record DNS `k3-streamlit.aldio.dev` di zona `aldio.dev` (`cf dns records delete <record-id> --zone aldio.dev`).
  4. `rm -rf ~/deploy/k3-dashboard`

## Mengolah ulang data

1. Unduh *Online Retail II* dari UCI (dataset 502):
   <https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip> (±45,6 MB),
   lalu ekstrak `online_retail_II.xlsx` ke `data/raw/`.
2. Pasang dependensi dan jalankan:

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -I scripts/build_data.py   # tulis site/data/recomputed.js dan dashboard/explore.json
.venv/bin/python -I scripts/verify.py       # tes: angka kunci deck harus tetap cocok
.venv/bin/python -I tests/smoke_streamlit.py  # tes: aplikasi Streamlit jalan tanpa error
```

Kalau mengubah angka deck, edit `site/data/deck.json` lalu jalankan
`python3 -I scripts/build_deck_js.py` agar versi HTML ikut berubah.

## Notebook: menghitung ulang dashboard

`notebooks/Kelompok3_Online_Retail_II.ipynb` menghitung setiap KPI, grafik, dan tabel di lima
halaman dashboard langsung dari file UCI. Judul bagiannya sama dengan nama halaman. Stack-nya
mengikuti deck: PySpark 4.3 (Spark SQL dan MLlib: KMeans, GBTRegressor, RandomForest, GBTClassifier,
LogisticRegression, FPGrowth), statsmodels (OLS, SARIMAX), scipy (BG/NBD, Gamma-Gamma), dan matplotlib.

- **Hasil model** (forecast mingguan, demand per SKU, kebijakan stok, churn, CLV, kampanye,
  gravity model, FP-Growth) dilatih ulang dengan metode yang disebut deck, lalu dicetak
  bersebelahan dengan angka deck. Deck tidak merinci hiperparameter dan fiturnya, jadi hasilnya
  mendekati tetapi tidak sama.
- **Cek data** membandingkan 44 angka deck: 39 sama persis, dan notebook sama dengan dashboard
  untuk 44 dari 44. Lima selisihnya sama dengan yang tercantum di bagian berikut.
- **Output** ikut di-commit dan hanya berisi agregat: tidak ada daftar pelanggan atau Customer ID.
  Jalan penuh terakhir dengan kernel baru: 9,8 menit (585 detik) di mesin ARM 4 vCPU yang dibatasi
  5 GB RAM dan 1,5 core, dengan puncak memori 2,6 GB.

Menjalankan sendiri (Python 3.12 dan Java 17), dari folder repo:

```bash
python3 -m venv .venv && .venv/bin/pip install -r notebooks/requirements.txt
.venv/bin/jupyter lab notebooks/
```

Atau tanpa membuka browser:

```bash
cd notebooks && ../.venv/bin/jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=1200 Kelompok3_Online_Retail_II.ipynb
```

Sel pertama mengunduh file UCI ke `data/raw/` kalau belum ada, lalu notebook membuat cache CSV di
`data/cache/` dan menyimpan data World Bank serta kurs ECB di `data/external/`. Spark sengaja
dibatasi (`local[2]`, driver 1,5 GB, 4 partisi shuffle) agar aman di laptop. Di Google Colab,
jalankan dulu sel "Colab" di bagian atas notebook.

## Dari mana tiap angka berasal

Setiap kartu grafik punya label sumber:

- **Deck · slide NN**: angka yang tercetak di slide itu. Tidak ada angka yang ditebak
  dari gambar grafik.
- **Dihitung ulang · data UCI**: grafik yang di deck hanya digambar tanpa angka
  (revenue bulanan, order per hari, kurva Lorenz, retensi kohort, revenue mingguan
  Sep–Nov 2011), dihitung ulang dari file mentah.

Tab **Cek data** membandingkan 44 angka deck dengan hasil olah ulang: 39 sama persis.
Lima selisih kecil: langkah “pisahkan kode non-produk” (2 baris), produk terjual
Tahun-1 (4.073 vs 4.072), produk kelas A (22,1% · 1.038 vs 21,9% · 1.037 SKU),
kelas C (51,3% vs 51,6%), dan retensi kohort Des 2009 bulan ke-12 (38% vs 34%).

Angka model (forecast, churn, CLV, newsvendor, knapsack, FP-Growth, gravity model)
diambil dari deck; dashboard tidak melatih ulang modelnya. Simulator newsvendor di tab
Prescriptive hanya menghitung rumus deck `s* = Cu / (Cu + Co)`. Model yang dilatih ulang
ada di notebook (lihat bagian sebelumnya).

## Alur kerja Git

Trunk-based development: `main` adalah trunk dan selalu siap dirilis. Setiap
perubahan dibuat di branch pendek (`feature/…`, `fix/…`, `chore/…`) dengan
Conventional Commits (`feat(site): …`, `fix(data): …`), lalu digabung ke `main`
setelah dicek. Jangan commit langsung ke `main`.

## Lisensi pihak ketiga

- Data: UCI Online Retail II (Daqing Chen), CC BY 4.0.
- Apache ECharts 5.6.0, Apache-2.0 (`site/assets/vendor/LICENSE-echarts.txt`).
- Manrope, SIL Open Font License (`site/assets/vendor/LICENSE-manrope.txt`).
- Ikon dan gaya visual dari pitch deck Kelompok 3.
