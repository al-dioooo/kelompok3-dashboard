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
diambil dari deck; modelnya tidak dilatih ulang. Simulator newsvendor di tab
Prescriptive hanya menghitung rumus deck `s* = Cu / (Cu + Co)`.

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
