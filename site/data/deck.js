// GENERATED from site/data/deck.json by scripts/build_deck_js.py. Do not edit by hand.
// Every value is copied from the printed text of the Kelompok 3 pitch deck;
// the slide for each block is listed under _slides.
window.DECK = {
  "_slides": {
    "team": "01",
    "kpi": "02",
    "findings": "02",
    "sources": "03",
    "funnel": "03",
    "top10Correction": "03",
    "ladder": "04",
    "topRevenue": "05",
    "topQty": "05",
    "abc": "05",
    "seasonIndex": "06",
    "ordersByHour": "06",
    "seasonTiles": "06",
    "orderTiles": "06",
    "bridgeKpi": "07",
    "bridge": "07",
    "bridgeTotal": "07",
    "flow": "07",
    "composition": "07",
    "segments": "08",
    "concentration": "08",
    "gravity": "09",
    "fx": "09",
    "holidays": "09",
    "priceTier": "09",
    "backtestModels": "10",
    "backtestPeak": "10",
    "forecast13": "10",
    "skuWape": "10",
    "skuNote": "10",
    "auc": "11",
    "lift": "11",
    "clvTotal": "11",
    "clv": "11",
    "clvNote": "11",
    "newsvendor": "12",
    "policies": "12",
    "policyOutcomes": "12",
    "stockPlan": "12",
    "campaign": "13",
    "markets": "14",
    "marketsNew": "14",
    "bundles": "14",
    "bundleNote": "14",
    "calendarActions": "14",
    "pipeline": "15",
    "stack": "15",
    "decisions": "16"
  },
  "team": [
    "Dika Aprilio Wibowo",
    "Yulian Adiprana",
    "Hesa Raya Untara",
    "Andi Afgan Anshar"
  ],
  "kpi": [
    {
      "metric": "Net revenue",
      "y1": "£9,16 jt",
      "y2": "£9,33 jt",
      "delta": "+1,9%",
      "good": true
    },
    {
      "metric": "Order",
      "y1": "19.743",
      "y2": "18.957",
      "delta": "−4,0%",
      "good": false
    },
    {
      "metric": "Pelanggan aktif",
      "y1": "4.239",
      "y2": "4.293",
      "delta": "+1,3%",
      "good": true
    },
    {
      "metric": "Nilai per order",
      "y1": "£476",
      "y2": "£508",
      "delta": "+6,8%",
      "good": true
    },
    {
      "metric": "Unit per order",
      "y1": "285",
      "y2": "277",
      "delta": "−2,8%",
      "good": false
    },
    {
      "metric": "Produk terjual",
      "y1": "4.072",
      "y2": "3.796",
      "delta": "−6,8%",
      "good": false
    },
    {
      "metric": "Cancellation",
      "y1": "2,6%",
      "y2": "3,1%",
      "delta": "+0,6 poin",
      "good": false
    }
  ],
  "findings": [
    {
      "value": "1,83×",
      "text": "revenue November dibanding rata-rata bulan: puncak selalu Sep–Nov",
      "icon": "ikon-gift.png",
      "accent": true
    },
    {
      "value": "1.531",
      "text": "pelanggan Tahun-1 tidak kembali di Tahun-2, senilai £1,02 jt",
      "icon": "ikon-churn.png"
    },
    {
      "value": "3,1%",
      "text": "cancellation rate Tahun-2, naik dari 2,6% di Tahun-1",
      "icon": "ikon-basket.png"
    },
    {
      "value": "30 order",
      "text": "di hari Sabtu selama dua tahun: toko praktis tutup",
      "icon": "ikon-calendar.png"
    }
  ],
  "sources": [
    {
      "name": "Online Retail II · UCI",
      "desc": "1.067.371 transaksi, 8 kolom, 43 negara (Des 2009–Des 2011)",
      "use": "SEMUA LEVEL"
    },
    {
      "name": "World Development Indicators",
      "desc": "World Bank API: populasi, GDP/kapita, % internet, koordinat",
      "use": "DIAGNOSTIC · PRESCRIPTIVE"
    },
    {
      "name": "Euro reference rates · ECB",
      "desc": "Kurs harian EUR/GBP dan USD/GBP 2009–2011",
      "use": "DIAGNOSTIC"
    },
    {
      "name": "UK public holidays",
      "desc": "Library holidays: bank holiday Inggris 2009–2012",
      "use": "DIAGNOSTIC · PREDICTIVE"
    },
    {
      "name": "Taksonomi kategori produk",
      "desc": "Dataset turunan: 13 kategori dari kolom Description",
      "use": "DESCRIPTIVE"
    }
  ],
  "funnel": [
    {
      "step": "Data mentah",
      "rows": 1067371
    },
    {
      "step": "Hapus duplikat persis",
      "rows": 1033036
    },
    {
      "step": "Pisahkan kode non-produk",
      "rows": 1027216
    },
    {
      "step": "Hapus Price ≤ 0",
      "rows": 1021254
    }
  ],
  "top10Correction": [
    {
      "before": "REGENCY CAKESTAND 3 TIER",
      "beforeVal": "£327,8 rb",
      "after": "REGENCY CAKESTAND 3 TIER",
      "afterVal": "£314 rb"
    },
    {
      "before": "DOTCOM POSTAGE · bukan produk",
      "beforeVal": "£322,6 rb",
      "after": "WHITE HANGING HEART T-LIGHT HOLDER",
      "afterVal": "£251,8 rb",
      "wrong": true
    },
    {
      "before": "WHITE HANGING HEART T-LIGHT HOLDER",
      "beforeVal": "£257,5 rb",
      "after": "JUMBO BAG RED RETROSPOT",
      "afterVal": "£180,5 rb"
    },
    {
      "before": "JUMBO BAG RED RETROSPOT",
      "beforeVal": "£148,8 rb",
      "after": "PARTY BUNTING",
      "afterVal": "£147,1 rb"
    },
    {
      "before": "PARTY BUNTING",
      "beforeVal": "£147,9 rb",
      "after": "ASSORTED COLOUR BIRD ORNAMENT",
      "afterVal": "£128,6 rb"
    },
    {
      "before": "ASSORTED COLOUR BIRD ORNAMENT",
      "beforeVal": "£131,4 rb",
      "after": "PAPER CHAIN KIT 50'S CHRISTMAS",
      "afterVal": "£116,3 rb"
    },
    {
      "before": "PAPER CHAIN KIT 50'S CHRISTMAS",
      "beforeVal": "£121,7 rb",
      "after": "CHILLI LIGHTS",
      "afterVal": "£79,9 rb"
    },
    {
      "before": "POSTAGE · bukan produk",
      "beforeVal": "£112,3 rb",
      "after": "SMALL POPCORN HOLDER",
      "afterVal": "£78,9 rb",
      "wrong": true
    }
  ],
  "ladder": [
    {
      "level": "Descriptive",
      "q": "Apa yang terjadi?",
      "methods": [
        "Agregasi groupBy & countDistinct",
        "ABC / Pareto produk",
        "Heatmap hari × jam"
      ],
      "value": "21,9%",
      "valueText": "produk menghasilkan 80% revenue",
      "tools": [
        "groupBy · agg",
        "Parquet"
      ]
    },
    {
      "level": "Diagnostic",
      "q": "Kenapa terjadi?",
      "methods": [
        "Revenue bridge (LMDI)",
        "Cohort retention & STL",
        "K-Means RFM · gravity model"
      ],
      "value": "−4,3%",
      "valueText": "frekuensi order per pelanggan",
      "tools": [
        "KMeans",
        "Window"
      ]
    },
    {
      "level": "Predictive",
      "q": "Apa yang akan terjadi?",
      "methods": [
        "Seasonal ratio vs naive",
        "Spark GBT untuk 696 SKU",
        "BG/NBD + Random Forest"
      ],
      "value": "12,1%",
      "valueText": "galat (WAPE) meramal peak 2011",
      "tools": [
        "GBTRegressor",
        "RandomForest"
      ]
    },
    {
      "level": "Prescriptive",
      "q": "Apa yang harus dilakukan?",
      "methods": [
        "Newsvendor untuk stok",
        "Knapsack untuk kampanye",
        "FP-Growth untuk bundle"
      ],
      "value": "£78,7 rb",
      "valueText": "profit kampanye retensi / tahun",
      "tools": [
        "FPGrowth",
        "Optimasi"
      ]
    }
  ],
  "topRevenue": [
    {
      "name": "REGENCY CAKESTAND 3 TIER",
      "value": 314,
      "label": "£314 rb",
      "rank": "qty #51"
    },
    {
      "name": "WHITE HANGING HEART T-LIGHT HOLDER",
      "value": 251.8,
      "label": "£251,8 rb",
      "rank": "qty #4"
    },
    {
      "name": "JUMBO BAG RED RETROSPOT",
      "value": 180.5,
      "label": "£180,5 rb",
      "rank": "qty #2"
    },
    {
      "name": "PARTY BUNTING",
      "value": 147.1,
      "label": "£147,1 rb",
      "rank": "qty #38"
    },
    {
      "name": "ASSORTED COLOUR BIRD ORNAMENT",
      "value": 128.6,
      "label": "£128,6 rb",
      "rank": "qty #6"
    },
    {
      "name": "PAPER CHAIN KIT 50'S CHRISTMAS",
      "value": 116.3,
      "label": "£116,3 rb",
      "rank": "qty #23"
    },
    {
      "name": "CHILLI LIGHTS",
      "value": 79.9,
      "label": "£79,9 rb",
      "rank": "qty #113"
    },
    {
      "name": "SMALL POPCORN HOLDER",
      "value": 78.9,
      "label": "£78,9 rb",
      "rank": "qty #5"
    },
    {
      "name": "JUMBO BAG PINK POLKADOT",
      "value": 75.5,
      "label": "£75,5 rb",
      "rank": "qty #17"
    },
    {
      "name": "ROTATING SILVER ANGELS T-LIGHT …",
      "value": 71,
      "label": "£71 rb",
      "rank": "qty #58"
    }
  ],
  "topQty": [
    {
      "name": "WORLD WAR 2 GLIDERS ASSTD DESIG…",
      "value": 104.4,
      "label": "104,4 rb",
      "rank": "rev #152"
    },
    {
      "name": "JUMBO BAG RED RETROSPOT",
      "value": 96,
      "label": "96 rb",
      "rank": "rev #3"
    },
    {
      "name": "PACK OF 72 RETROSPOT CAKE CASES",
      "value": 93.8,
      "label": "93,8 rb",
      "rank": "rev #30"
    },
    {
      "name": "WHITE HANGING HEART T-LIGHT HOLDER",
      "value": 91.1,
      "label": "91,1 rb",
      "rank": "rev #2"
    },
    {
      "name": "SMALL POPCORN HOLDER",
      "value": 87.7,
      "label": "87,7 rb",
      "rank": "rev #8"
    },
    {
      "name": "ASSORTED COLOUR BIRD ORNAMENT",
      "value": 79.6,
      "label": "79,6 rb",
      "rank": "rev #5"
    },
    {
      "name": "BROCADE RING PURSE",
      "value": 69.6,
      "label": "69,6 rb",
      "rank": "rev #297"
    },
    {
      "name": "PACK OF 60 PINK PAISLEY CAKE CA…",
      "value": 55.8,
      "label": "55,8 rb",
      "rank": "rev #118"
    },
    {
      "name": "60 TEATIME FAIRY CAKE CASES",
      "value": 53.7,
      "label": "53,7 rb",
      "rank": "rev #127"
    },
    {
      "name": "ASSORTED COLOURS SILK FAN",
      "value": 43.3,
      "label": "43,3 rb",
      "rank": "rev #94"
    }
  ],
  "abc": [
    {
      "value": "21,9%",
      "text": "produk (1.037 SKU kelas A) menghasilkan 80% revenue"
    },
    {
      "value": "4 produk",
      "text": "masuk Top 10 qty dan Top 10 revenue"
    },
    {
      "value": "51,6%",
      "text": "produk (kelas C) hanya menyumbang 5% revenue"
    }
  ],
  "seasonIndex": {
    "labels": [
      "Jan",
      "Feb",
      "Mar",
      "Apr",
      "Mei",
      "Jun",
      "Jul",
      "Agu",
      "Sep",
      "Okt",
      "Nov",
      "Des"
    ],
    "values": [
      0.77,
      0.67,
      0.93,
      0.73,
      0.87,
      0.9,
      0.84,
      0.88,
      1.2,
      1.38,
      1.83,
      1
    ]
  },
  "ordersByHour": {
    "labels": [
      "07.00",
      "08.00",
      "09.00",
      "10.00",
      "11.00",
      "12.00",
      "13.00",
      "14.00",
      "15.00",
      "16.00",
      "17.00",
      "18.00",
      "19.00"
    ],
    "values": [
      76,
      995,
      2720,
      4563,
      4837,
      6369,
      5638,
      4974,
      4487,
      2628,
      1381,
      465,
      330
    ]
  },
  "seasonTiles": [
    {
      "value": "77%",
      "text": "revenue Christmas & Seasonal jatuh di Sep–Nov"
    },
    {
      "value": "54%",
      "text": "revenue Comfort (hot water bottle, hand warmer) di Sep–Nov"
    }
  ],
  "orderTiles": [
    {
      "value": "£301",
      "text": "median nilai order (148 unit): pola pembeli grosir"
    },
    {
      "value": "89%",
      "text": "revenue berasal dari order ≥ £250, yang hanya 57% jumlah order"
    },
    {
      "value": "£370",
      "text": "nilai order hari Minggu vs £515 hari kerja: pembeli eceran"
    }
  ],
  "bridgeKpi": [
    {
      "label": "Pelanggan ber-ID",
      "value": "+1,3%",
      "sub": "4.239 → 4.293"
    },
    {
      "label": "Order per pelanggan",
      "value": "−4,3%",
      "sub": "4,29 → 4,11 order per tahun",
      "focus": true
    },
    {
      "label": "Nilai per order",
      "value": "+1,9%",
      "sub": "£458 → £467"
    },
    {
      "label": "Retensi Tahun-1 → 2",
      "value": "63,9%",
      "sub": "2.708 dari 4.239 kembali"
    }
  ],
  "bridge": [
    {
      "factor": "Jumlah pelanggan",
      "value": 104.8,
      "label": "+£104,8 rb"
    },
    {
      "factor": "Frekuensi order",
      "value": -366.4,
      "label": "−£366,4 rb",
      "note": "penekan terbesar"
    },
    {
      "factor": "Nilai per order (AOV)",
      "value": 155.3,
      "label": "+£155,3 rb"
    },
    {
      "factor": "Penjualan guest",
      "value": 342.4,
      "label": "+£342,4 rb"
    },
    {
      "factor": "Cancellation",
      "value": -61.3,
      "label": "−£61,3 rb"
    }
  ],
  "bridgeTotal": {
    "from": "£9,16 jt",
    "to": "£9,33 jt",
    "delta": "+£174,8 rb"
  },
  "flow": [
    {
      "group": "Pelanggan hilang",
      "customers": "1.531",
      "value": -1020,
      "label": "−£1,02 jt"
    },
    {
      "group": "Pelanggan lama (berubah)",
      "customers": "2.708",
      "value": -548,
      "label": "−£548 rb"
    },
    {
      "group": "Pelanggan baru",
      "customers": "1.585",
      "value": 1400,
      "label": "+£1,40 jt"
    }
  ],
  "composition": [
    {
      "label": "bertahan",
      "count": 2708,
      "pct": 63
    },
    {
      "label": "baru",
      "count": 1585,
      "pct": 37
    }
  ],
  "segments": [
    {
      "name": "Champions",
      "pctCust": 20,
      "pctRev": 74,
      "customers": "1.189",
      "recency": "17 hari",
      "freq": "13×",
      "median": "£4.809",
      "p90": "84%",
      "action": "Account manager"
    },
    {
      "name": "Promising",
      "pctCust": 22,
      "pctRev": 6,
      "customers": "1.253",
      "recency": "24 hari",
      "freq": "3×",
      "median": "£705",
      "p90": "54%",
      "action": "Dorong order ke-2"
    },
    {
      "name": "At Risk",
      "pctCust": 25,
      "pctRev": 16,
      "customers": "1.443",
      "recency": "184 hari",
      "freq": "4×",
      "median": "£1.430",
      "p90": "42%",
      "action": "Telepon win-back",
      "focus": true
    },
    {
      "name": "Hibernating",
      "pctCust": 33,
      "pctRev": 4,
      "customers": "1.950",
      "recency": "402 hari",
      "freq": "1×",
      "median": "£266",
      "p90": "18%",
      "action": "Email murah"
    }
  ],
  "concentration": [
    {
      "value": "31%",
      "text": "revenue dipegang 1% pelanggan teratas"
    },
    {
      "value": "63%",
      "text": "revenue dari 10% teratas · Gini 0,74"
    }
  ],
  "gravity": {
    "r2": "0,55",
    "n": 36,
    "coef": [
      {
        "name": "Pengguna internet",
        "value": 0.42
      },
      {
        "name": "GDP per kapita",
        "value": 0.74
      },
      {
        "name": "Jarak dari London",
        "value": -0.7
      }
    ],
    "countries": [
      {
        "name": "Netherlands",
        "actual": 22,
        "predicted": 51
      },
      {
        "name": "Ireland",
        "actual": 3,
        "predicted": 22.3
      },
      {
        "name": "Belgium",
        "actual": 29,
        "predicted": 39.9
      },
      {
        "name": "Switzerland",
        "actual": 22,
        "predicted": 25.5
      },
      {
        "name": "Denmark",
        "actual": 12,
        "predicted": 15.5
      },
      {
        "name": "Spain",
        "actual": 38,
        "predicted": 21.4
      },
      {
        "name": "France",
        "actual": 93,
        "predicted": 73.1
      },
      {
        "name": "Germany",
        "actual": 107,
        "predicted": 45
      }
    ]
  },
  "fx": {
    "r": "0,04",
    "detail": "p = 0,84; perubahan bulanan r = 0,15 (p = 0,49). Rasio revenue Eurozone/UK tidak mengikuti kurs EUR per GBP."
  },
  "holidays": {
    "effect": "−19%",
    "detail": "revenue minggu bank holiday vs minggu sekitarnya; toko tutup di 17 dari 17 bank holiday",
    "events": [
      {
        "name": "Royal Wedding 2011",
        "value": 0.55
      },
      {
        "name": "Spring Bank Holiday",
        "value": 0.6
      },
      {
        "name": "May Day 2011",
        "value": 0.9
      },
      {
        "name": "Good Friday 2010",
        "value": 1.02
      }
    ]
  },
  "priceTier": {
    "detail": "median qty per baris di £2,55 vs £2,95 (White Hanging Heart). 30 dari 30 produk teratas: qty besar = harga lebih murah.",
    "prices": [
      "£2,55",
      "£2,95",
      "£5,79",
      "£5,91",
      "£6,63"
    ],
    "qty": [
      32,
      6,
      1,
      2,
      2
    ]
  },
  "backtestModels": [
    {
      "model": "Seasonal ratio",
      "wape": "12,1%",
      "bias": "+3,9%",
      "note": "terbaik, dipakai",
      "best": true
    },
    {
      "model": "Harmonic regression",
      "wape": "14,4%",
      "bias": "−4,3%",
      "note": ""
    },
    {
      "model": "Seasonal naive",
      "wape": "15,7%",
      "bias": "−4,5%",
      "note": "baseline"
    },
    {
      "model": "SARIMAX (log + Fourier)",
      "wape": "36,2%",
      "bias": "—",
      "note": "ditolak: tidak stabil"
    }
  ],
  "backtestPeak": "Puncak aktual £369 rb · ratio £359 rb",
  "forecast13": {
    "labels": [
      "5/12",
      "12/12",
      "19/12",
      "26/12",
      "2/1",
      "9/1",
      "16/1",
      "23/1",
      "30/1",
      "6/2",
      "13/2",
      "20/2",
      "27/2"
    ],
    "values": [
      268,
      193,
      95,
      69,
      103,
      147,
      144,
      122,
      112,
      119,
      127,
      136,
      132
    ],
    "total": "£1,77 jt"
  },
  "skuWape": [
    {
      "model": "Spark GBT",
      "value": 47.5
    },
    {
      "model": "Seasonal naive",
      "value": 59.2
    },
    {
      "model": "Ratio (meledak)",
      "value": 306.8
    }
  ],
  "skuNote": "352.872 baris latih (SKU × origin × horizon) · 696 SKU kelas A = 61% revenue · fitur utama: kategori, level demand, pertumbuhan YoY",
  "auc": [
    {
      "model": "Random Forest (Spark)",
      "value": 0.797
    },
    {
      "model": "BG/NBD (tanpa ML)",
      "value": 0.792
    },
    {
      "model": "Gradient-Boosted Trees",
      "value": 0.789
    },
    {
      "model": "Logistic Regression",
      "value": 0.784
    }
  ],
  "lift": {
    "labels": [
      "D1",
      "D2",
      "D3",
      "D4",
      "D5",
      "D6",
      "D7",
      "D8",
      "D9",
      "D10"
    ],
    "values": [
      2.1,
      1.7,
      1.5,
      1.3,
      0.9,
      0.8,
      0.6,
      0.5,
      0.4,
      0.2
    ]
  },
  "clvTotal": "£8,95 jt",
  "clv": [
    {
      "segment": "Champions",
      "customers": "1.189",
      "p90": "84%",
      "total": "£5,88 jt",
      "totalNum": 5880,
      "perCust": "£2.491"
    },
    {
      "segment": "Promising",
      "customers": "1.253",
      "p90": "54%",
      "total": "£1,47 jt",
      "totalNum": 1470,
      "perCust": "£862"
    },
    {
      "segment": "At Risk",
      "customers": "1.443",
      "p90": "42%",
      "total": "£1,07 jt",
      "totalNum": 1070,
      "perCust": "£585"
    },
    {
      "segment": "Hibernating",
      "customers": "1.950",
      "p90": "18%",
      "total": "£531 rb",
      "totalNum": 531,
      "perCust": "£205"
    }
  ],
  "clvNote": "BG/NBD memprediksi 3.784 transaksi vs 4.925 aktual di holdout (−23%) karena holdout jatuh di peak season. Korelasi per kelompok frekuensi tetap 0,81.",
  "newsvendor": {
    "cu": 0.45,
    "co": 0.165,
    "sStar": "73%",
    "text": "Kehabisan stok 2,7× lebih mahal dari kelebihan stok, jadi stok ditambah sampai peluang cukupnya 73%."
  },
  "policies": [
    {
      "policy": "Spark GBT + SF",
      "costVal": "£206,7 rb",
      "costTest": "£264,8 rb",
      "fill": "77,2%",
      "stockout": "37,6%",
      "stock": "£1,76 jt",
      "status": "termahal"
    },
    {
      "policy": "Naif + SF",
      "costVal": "£171,5 rb",
      "costTest": "£207,2 rb",
      "fill": "88,4%",
      "stockout": "21,1%",
      "stock": "£2,23 jt",
      "status": "modal terbesar"
    },
    {
      "policy": "Ensemble GBT + naif",
      "costVal": "£146,0 rb",
      "costTest": "£197,2 rb",
      "fill": "82,9%",
      "stockout": "32,3%",
      "stock": "£1,75 jt",
      "status": "terpilih",
      "best": true
    },
    {
      "policy": "Naif polos (tahun lalu)",
      "costVal": "£170,3 rb",
      "costTest": "£204,4 rb",
      "fill": "87,7%",
      "stockout": "22,6%",
      "stock": "£2,17 jt",
      "status": "pembanding"
    }
  ],
  "policyOutcomes": [
    {
      "title": "Biaya −£7,3 rb",
      "text": "vs naif polos di peak 2011 (£197,2 rb vs £204,4 rb)"
    },
    {
      "title": "Modal −£415 rb",
      "text": "stok lebih ramping: £1,75 jt vs £2,17 jt"
    },
    {
      "title": "Trade-off fill rate",
      "text": "82,9% vs 87,7%: pilih biaya atau ketersediaan"
    }
  ],
  "stockPlan": {
    "items": [
      {
        "name": "REGENCY CAKESTAND 3 TIER",
        "units": "4.783 unit",
        "value": "£60 rb"
      },
      {
        "name": "WHITE HANGING HEART T-LIGHT HOLDER",
        "units": "15.223 unit",
        "value": "£42 rb"
      },
      {
        "name": "JUMBO BAG RED RETROSPOT",
        "units": "15.160 unit",
        "value": "£28 rb"
      }
    ],
    "total": "£1,62 jt",
    "note": "total nilai stok 696 SKU · reorder point = demand × L + z·σ·√L"
  },
  "campaign": {
    "roi": "5,2×",
    "profit": "£78,7 rb",
    "budget": "£15 rb",
    "customers": "5.800",
    "costPer": "£2,6",
    "actions": [
      {
        "name": "Telepon",
        "spend": "£14.160",
        "gain": "+£64,2 rb",
        "count": "708",
        "desc": "pelanggan · bernilai tinggi & berisiko churn",
        "share": 94
      },
      {
        "name": "Voucher",
        "spend": "£340",
        "gain": "+£952",
        "count": "88",
        "desc": "pelanggan · diskon 10%, hanya sedikit",
        "share": 2
      },
      {
        "name": "Email",
        "spend": "£500",
        "gain": "+£13,5 rb",
        "count": "5.004",
        "desc": "pelanggan · pengingat murah untuk sisanya",
        "share": 3
      }
    ],
    "formula": [
      [
        "Risiko churn",
        "Random Forest"
      ],
      [
        "Nilai belanja",
        "per tahun"
      ],
      [
        "Margin",
        "45%"
      ],
      [
        "Efek aksi",
        "+2% / +8% / +15%"
      ],
      [
        "Biaya aksi",
        "£0,10 · voucher · £20"
      ],
      [
        "Profit",
        "per pelanggan"
      ]
    ],
    "lessons": [
      {
        "title": "Telepon untuk nilai besar",
        "text": "Pelanggan grosir bernilai tinggi yang berisiko paling untung dihubungi langsung, meski £20 per telepon."
      },
      {
        "title": "Voucher jarang menang",
        "text": "Diskon 10% juga dibayar pelanggan yang tetap akan membeli, jadi hanya 88 pelanggan yang layak."
      },
      {
        "title": "Champions jarang disentuh",
        "text": "Risiko churn mereka 16%; budget lebih berguna untuk At Risk (58%) dan Promising (46%)."
      }
    ]
  },
  "markets": [
    {
      "name": "Netherlands",
      "value": 33.1,
      "label": "£33,1 rb"
    },
    {
      "name": "Ireland",
      "value": 22,
      "label": "£22,0 rb"
    },
    {
      "name": "United States",
      "value": 16.8,
      "label": "£16,8 rb"
    },
    {
      "name": "Czech Republic",
      "value": 13.3,
      "label": "£13,3 rb"
    },
    {
      "name": "Belgium",
      "value": 12.5,
      "label": "£12,5 rb"
    }
  ],
  "marketsNew": [
    {
      "name": "Rusia",
      "cust": "15,5 plg",
      "value": "£17,7 rb"
    },
    {
      "name": "Turki",
      "cust": "8,6 plg",
      "value": "£9,8 rb"
    },
    {
      "name": "Hungaria",
      "cust": "8,0 plg",
      "value": "£9,2 rb"
    },
    {
      "name": "Slovakia",
      "cust": "7,7 plg",
      "value": "£8,8 rb"
    }
  ],
  "bundles": [
    {
      "rule": "Jumbo Bag Red → Jumbo Bag Strawberry",
      "conf": "30%",
      "lift": "6,3×",
      "value": "£2,6 rb"
    },
    {
      "rule": "Jumbo Bag Red → Jumbo Bag Baroque",
      "conf": "28%",
      "lift": "5,8×",
      "value": "£2,3 rb"
    },
    {
      "rule": "Lunch Bag Red → Jumbo Bag Red",
      "conf": "36%",
      "lift": "3,6×",
      "value": "£2,2 rb"
    },
    {
      "rule": "Jumbo Bag Red → Jumbo Bag Pink Polkadot",
      "conf": "36%",
      "lift": "6,3×",
      "value": "£2,2 rb"
    },
    {
      "rule": "Jumbo Bag Red → Shopper Vintage Paisley",
      "conf": "29%",
      "lift": "5,2×",
      "value": "£1,9 rb"
    },
    {
      "rule": "Jumbo Bag Red → Jumbo Storage Bag Suki",
      "conf": "33%",
      "lift": "5,6×",
      "value": "£1,8 rb"
    }
  ],
  "bundleNote": "39.516 keranjang · 667 aturan · nilainya kecil dibanding retensi, jadi prioritas terakhir.",
  "calendarActions": [
    {
      "when": "Agustus",
      "what": "pre-season: katalog Natal, stok musiman naik"
    },
    {
      "when": "Sep–Nov",
      "what": "jaga ketersediaan stok kelas A"
    },
    {
      "when": "Jan–Feb",
      "what": "clearance sisa stok & kampanye win-back"
    },
    {
      "when": "Email",
      "what": "Selasa–Kamis 12.00, hindari minggu bank holiday"
    }
  ],
  "pipeline": [
    [
      "Konversi",
      "xlsx → CSV"
    ],
    [
      "Cleaning",
      "Spark + Parquet"
    ],
    [
      "Descriptive",
      "agregasi"
    ],
    [
      "Diagnostic",
      "LMDI · KMeans"
    ],
    [
      "Forecast",
      "GBTRegressor"
    ],
    [
      "Pelanggan",
      "BG/NBD · RF"
    ],
    [
      "Prescriptive",
      "optimasi · FPGrowth"
    ],
    [
      "Build",
      "data dashboard"
    ]
  ],
  "stack": [
    "PySpark 4.3",
    "Spark MLlib",
    "Parquet",
    "statsmodels",
    "scipy",
    "Next.js + ECharts",
    "Python 3.12 · Java 17"
  ],
  "decisions": [
    {
      "title": "Kampanye retensi bertarget",
      "text": "£15 rb → profit £78,7 rb/tahun · 708 telepon, 5.004 email"
    },
    {
      "title": "Stok peak: ensemble + service level 73%",
      "text": "modal stok −£415 rb dibanding cara naif"
    },
    {
      "title": "Pre-season mulai Agustus",
      "text": "77% revenue Christmas & Seasonal jatuh di Sep–Nov"
    },
    {
      "title": "Garap Netherlands, Ireland, Belgium",
      "text": "+59 pelanggan potensial ≈ £68 rb/tahun"
    },
    {
      "title": "Bundle “sering dibeli bersama”",
      "text": "≈ £25 rb/tahun · prioritas terakhir"
    }
  ]
};
