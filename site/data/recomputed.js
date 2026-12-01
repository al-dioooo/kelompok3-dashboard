window.RECOMPUTED = {
 "source": "UCI Online Retail II (dataset 502), online_retail_II.xlsx, dihitung ulang dengan pandas",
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
   "rows": 1027218
  },
  {
   "step": "Hapus Price ≤ 0",
   "rows": 1021254
  }
 ],
 "kpi": {
  "Tahun-1": {
   "net": 9156117.489999998,
   "gross": 9396642.3,
   "orders": 19743.0,
   "customers": 4239.0,
   "aov_gross": 475.94804740920836,
   "aov_net": 463.76525806614995,
   "units_per_order": 284.99518816795825,
   "products": 4073.0,
   "cancel_rate": 0.02559688900789594
  },
  "Tahun-2": {
   "net": 9330918.6,
   "gross": 9632728.400000002,
   "orders": 18957.0,
   "customers": 4293.0,
   "aov_gross": 508.13569657646264,
   "aov_net": 492.21493907263806,
   "units_per_order": 276.8759297357177,
   "products": 3796.0,
   "cancel_rate": 0.031331704525168584
  }
 },
 "monthly": {
  "labels": [
   "Des",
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
   "Nov"
  ],
  "tahun1": [
   778343.08,
   604831.79,
   525334.23,
   752102.13,
   636315.67,
   606299.14,
   670246.33,
   615861.59,
   661640.12,
   841556.7,
   1068984.91,
   1394601.8
  ],
  "tahun2": [
   758090.5,
   578855.19,
   499464.35,
   679329.21,
   482061.93,
   731004.77,
   723845.14,
   676812.08,
   701289.93,
   1011339.74,
   1061701.22,
   1427124.54
  ]
 },
 "season_index": {
  "1": 0.77,
  "2": 0.67,
  "3": 0.93,
  "4": 0.73,
  "5": 0.87,
  "6": 0.9,
  "7": 0.84,
  "8": 0.88,
  "9": 1.2,
  "10": 1.38,
  "11": 1.83,
  "12": 1.0
 },
 "orders_by_hour": {
  "labels": [
   "06.00",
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
   "19.00",
   "20.00"
  ],
  "orders": [
   1,
   76,
   995,
   2720,
   4563,
   4836,
   6369,
   5638,
   4974,
   4487,
   2628,
   1381,
   465,
   330,
   53
  ]
 },
 "orders_by_weekday": {
  "labels": [
   "Sen",
   "Sel",
   "Rab",
   "Kam",
   "Jum",
   "Sab",
   "Min"
  ],
  "orders": [
   6245,
   7147,
   7115,
   8167,
   5988,
   30,
   4824
  ]
 },
 "lorenz": {
  "x": [
   0,
   1,
   2,
   3,
   4,
   5,
   6,
   7,
   8,
   9,
   10,
   11,
   12,
   13,
   14,
   15,
   16,
   17,
   18,
   19,
   20,
   21,
   22,
   23,
   24,
   25,
   26,
   27,
   28,
   29,
   30,
   31,
   32,
   33,
   34,
   35,
   36,
   37,
   38,
   39,
   40,
   41,
   42,
   43,
   44,
   45,
   46,
   47,
   48,
   49,
   50,
   51,
   52,
   53,
   54,
   55,
   56,
   57,
   58,
   59,
   60,
   61,
   62,
   63,
   64,
   65,
   66,
   67,
   68,
   69,
   70,
   71,
   72,
   73,
   74,
   75,
   76,
   77,
   78,
   79,
   80,
   81,
   82,
   83,
   84,
   85,
   86,
   87,
   88,
   89,
   90,
   91,
   92,
   93,
   94,
   95,
   96,
   97,
   98,
   99,
   100
  ],
  "y": [
   0.0,
   0.0001,
   0.0003,
   0.0006,
   0.0009,
   0.0013,
   0.0017,
   0.0021,
   0.0026,
   0.0031,
   0.0037,
   0.0043,
   0.0049,
   0.0055,
   0.0063,
   0.007,
   0.0078,
   0.0086,
   0.0094,
   0.0104,
   0.0113,
   0.0123,
   0.0134,
   0.0145,
   0.0156,
   0.0168,
   0.018,
   0.0193,
   0.0205,
   0.0219,
   0.0233,
   0.0247,
   0.0262,
   0.0278,
   0.0294,
   0.0311,
   0.0329,
   0.0347,
   0.0366,
   0.0386,
   0.0407,
   0.0428,
   0.045,
   0.0474,
   0.0498,
   0.0523,
   0.0548,
   0.0575,
   0.0603,
   0.0631,
   0.0661,
   0.0692,
   0.0723,
   0.0756,
   0.079,
   0.0825,
   0.0861,
   0.0899,
   0.0938,
   0.0978,
   0.1019,
   0.1062,
   0.1107,
   0.1153,
   0.1201,
   0.1251,
   0.1304,
   0.1358,
   0.1414,
   0.1474,
   0.1535,
   0.1599,
   0.1666,
   0.1736,
   0.181,
   0.1885,
   0.1965,
   0.2049,
   0.2137,
   0.2231,
   0.2329,
   0.2432,
   0.2542,
   0.2656,
   0.2775,
   0.2905,
   0.304,
   0.3186,
   0.3339,
   0.3502,
   0.3683,
   0.3877,
   0.4088,
   0.4323,
   0.4587,
   0.4891,
   0.5232,
   0.5638,
   0.6154,
   0.6895,
   1.0
  ],
  "customers": 5838
 },
 "cohort": {
  "labels": [
   "B1",
   "B2",
   "B3",
   "B4",
   "B5",
   "B6",
   "B7",
   "B8",
   "B9",
   "B10",
   "B11",
   "B12"
  ],
  "kohort_des_2009": [
   35.0,
   33.3,
   42.5,
   37.9,
   36.0,
   37.6,
   34.4,
   33.8,
   36.2,
   42.2,
   49.6,
   37.6
  ],
  "pelanggan_baru": [
   21.0,
   21.5,
   21.1,
   19.4,
   18.6,
   18.4,
   18.6,
   16.4,
   15.0,
   13.5,
   14.0,
   18.4
  ]
 },
 "weekly_sep_nov_2011": {
  "labels": [
   "2011-09-05",
   "2011-09-12",
   "2011-09-19",
   "2011-09-26",
   "2011-10-03",
   "2011-10-10",
   "2011-10-17",
   "2011-10-24",
   "2011-10-31",
   "2011-11-07",
   "2011-11-14",
   "2011-11-21",
   "2011-11-28"
  ],
  "revenue": [
   185293.56,
   222269.79,
   319745.94,
   202358.82,
   300307.48,
   204251.49,
   259053.85,
   234202.83,
   288344.46,
   350123.4,
   369129.47,
   295233.31,
   306115.06
  ]
 },
 "top_revenue": [
  {
   "code": "22423",
   "name": "REGENCY CAKESTAND 3 TIER",
   "revenue": 314045.02
  },
  {
   "code": "85123A",
   "name": "WHITE HANGING HEART T-LIGHT HOLDER",
   "revenue": 251781.63
  },
  {
   "code": "85099B",
   "name": "JUMBO BAG RED RETROSPOT",
   "revenue": 180512.16
  },
  {
   "code": "47566",
   "name": "PARTY BUNTING",
   "revenue": 147079.73
  },
  {
   "code": "84879",
   "name": "ASSORTED COLOUR BIRD ORNAMENT",
   "revenue": 128550.42
  },
  {
   "code": "22086",
   "name": "PAPER CHAIN KIT 50'S CHRISTMAS ",
   "revenue": 116298.59
  },
  {
   "code": "79321",
   "name": "CHILLI LIGHTS",
   "revenue": 79905.13
  },
  {
   "code": "22197",
   "name": "SMALL POPCORN HOLDER",
   "revenue": 78903.62
  },
  {
   "code": "22386",
   "name": "JUMBO BAG PINK POLKADOT",
   "revenue": 75457.64
  },
  {
   "code": "84347",
   "name": "ROTATING SILVER ANGELS T-LIGHT HLDR",
   "revenue": 70969.95
  }
 ],
 "top_qty": [
  {
   "code": "84077",
   "name": "WORLD WAR 2 GLIDERS ASSTD DESIGNS",
   "qty": 104435
  },
  {
   "code": "85099B",
   "name": "JUMBO BAG RED RETROSPOT",
   "qty": 95963
  },
  {
   "code": "21212",
   "name": "PACK OF 72 RETROSPOT CAKE CASES",
   "qty": 93774
  },
  {
   "code": "85123A",
   "name": "WHITE HANGING HEART T-LIGHT HOLDER",
   "qty": 91082
  },
  {
   "code": "22197",
   "name": "SMALL POPCORN HOLDER",
   "qty": 87695
  },
  {
   "code": "84879",
   "name": "ASSORTED COLOUR BIRD ORNAMENT",
   "qty": 79571
  },
  {
   "code": "17003",
   "name": "BROCADE RING PURSE ",
   "qty": 69629
  },
  {
   "code": "21977",
   "name": "PACK OF 60 PINK PAISLEY CAKE CASES",
   "qty": 55842
  },
  {
   "code": "84991",
   "name": "60 TEATIME FAIRY CAKE CASES",
   "qty": 53678
  },
  {
   "code": "15036",
   "name": "ASSORTED COLOURS SILK FAN",
   "qty": 43343
  }
 ],
 "checks": [
  {
   "metric": "Baris mentah",
   "deck": "1.067.371",
   "recomputed": "1.067.371",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Setelah hapus duplikat",
   "deck": "1.033.036",
   "recomputed": "1.033.036",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Setelah pisahkan kode non-produk",
   "deck": "1.027.216",
   "recomputed": "1.027.218",
   "status": "selisih",
   "note": "selisih 2 baris"
  },
  {
   "metric": "Baris bersih (Price > 0)",
   "deck": "1.021.254",
   "recomputed": "1.021.254",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-1 net revenue",
   "deck": "£9,16 jt",
   "recomputed": "£9,16 jt",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-1 order",
   "deck": "19.743",
   "recomputed": "19.743",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-1 pelanggan aktif",
   "deck": "4.239",
   "recomputed": "4.239",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-1 nilai per order",
   "deck": "£476",
   "recomputed": "£476",
   "status": "sama",
   "note": "net/order £464"
  },
  {
   "metric": "Tahun-1 unit per order",
   "deck": "285",
   "recomputed": "285",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-1 produk terjual",
   "deck": "4.072",
   "recomputed": "4.073",
   "status": "selisih",
   "note": ""
  },
  {
   "metric": "Tahun-1 cancellation",
   "deck": "2,6%",
   "recomputed": "2,6%",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-2 net revenue",
   "deck": "£9,33 jt",
   "recomputed": "£9,33 jt",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-2 order",
   "deck": "18.957",
   "recomputed": "18.957",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-2 pelanggan aktif",
   "deck": "4.293",
   "recomputed": "4.293",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-2 nilai per order",
   "deck": "£508",
   "recomputed": "£508",
   "status": "sama",
   "note": "net/order £492"
  },
  {
   "metric": "Tahun-2 unit per order",
   "deck": "277",
   "recomputed": "277",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-2 produk terjual",
   "deck": "3.796",
   "recomputed": "3.796",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Tahun-2 cancellation",
   "deck": "3,1%",
   "recomputed": "3,1%",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Revenue Nov 2011",
   "deck": "£1,43 jt",
   "recomputed": "£1,43 jt",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Indeks musiman November",
   "deck": "1,83",
   "recomputed": "1,83",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Indeks musiman Februari",
   "deck": "0,67",
   "recomputed": "0,67",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Order pukul 12.00",
   "deck": "6.369",
   "recomputed": "6.369",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Order pukul 07.00",
   "deck": "76",
   "recomputed": "76",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Order hari Sabtu (seluruh periode)",
   "deck": "30",
   "recomputed": "30",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Median nilai order",
   "deck": "£301",
   "recomputed": "£301",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Median unit per order",
   "deck": "148",
   "recomputed": "148",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Porsi revenue dari order ≥ £250",
   "deck": "89%",
   "recomputed": "89%",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Porsi order ≥ £250",
   "deck": "57%",
   "recomputed": "57%",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Nilai order rata-rata Minggu",
   "deck": "£370",
   "recomputed": "£370",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Nilai order rata-rata hari kerja",
   "deck": "£515",
   "recomputed": "£515",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Top-1 revenue (REGENCY CAKESTAND 3 TIER)",
   "deck": "£314 rb",
   "recomputed": "£314 rb",
   "status": "sama",
   "note": "REGENCY CAKESTAND 3 TIER"
  },
  {
   "metric": "Top-1 kuantitas (WORLD WAR 2 GLIDERS)",
   "deck": "104,4 rb",
   "recomputed": "104,4 rb",
   "status": "sama",
   "note": "WORLD WAR 2 GLIDERS ASSTD DESIGNS"
  },
  {
   "metric": "Produk kelas A (80% revenue)",
   "deck": "21,9% · 1.037 SKU",
   "recomputed": "22,1% · 1.038 SKU",
   "status": "selisih",
   "note": ""
  },
  {
   "metric": "Produk kelas C (5% revenue)",
   "deck": "51,6%",
   "recomputed": "51,3%",
   "status": "selisih",
   "note": ""
  },
  {
   "metric": "Revenue dipegang 1% pelanggan teratas",
   "deck": "31%",
   "recomputed": "31%",
   "status": "sama",
   "note": "n=5.838"
  },
  {
   "metric": "Revenue dipegang 10% pelanggan teratas",
   "deck": "63%",
   "recomputed": "63%",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Koefisien Gini",
   "deck": "0,74",
   "recomputed": "0,74",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Retensi kohort Des 2009 bulan ke-12",
   "deck": "34%",
   "recomputed": "38%",
   "status": "selisih",
   "note": ""
  },
  {
   "metric": "Retensi pelanggan baru bulan ke-12",
   "deck": "18%",
   "recomputed": "18%",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Pelanggan hilang",
   "deck": "1.531 · −£1,02 jt",
   "recomputed": "1.531 · −£1,02 jt",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Pelanggan bertahan",
   "deck": "2.708 · −£548 rb",
   "recomputed": "2.708 · −£548 rb",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Pelanggan baru",
   "deck": "1.585 · +£1,40 jt",
   "recomputed": "1.585 · +£1,40 jt",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Perubahan net revenue Tahun-1 → Tahun-2",
   "deck": "+£174,8 rb",
   "recomputed": "+£174,8 rb",
   "status": "sama",
   "note": ""
  },
  {
   "metric": "Puncak revenue mingguan aktual Sep–Nov 2011",
   "deck": "£369 rb",
   "recomputed": "£369 rb",
   "status": "sama",
   "note": "minggu 14 Nov"
  }
 ]
};
