# Pirmais modelis no nulles

Neliels mašīnmācīšanās projekts ar UCI Adult datu kopu. No 1994. gada ASV tautas skaitīšanas datu izlasē esošajām pazīmēm modelis mēģina paredzēt, vai ierakstā norādītie gada ienākumi pārsniedz 50 000 ASV dolāru. Datu kopa ir vēsturiska un satur trūkstošo vērtību marķierus, tāpēc projekts demonstrē arī vienkāršu tīrīšanu.

## Struktūra

```text
modelis_no_nulles/
├── dati/
│   ├── adult.data
│   └── AVOTS.txt
├── 01_tirisana.py
├── 02_modelis.py
├── tirs.csv
├── rezultati.md
└── README.md
```

`dati/adult.data` ir lejupielādētais oriģinālais fails, bet `dati/AVOTS.txt` norāda tā avotu, lejupielādes datumu un licenci. Modelis paredz, vai ienākumu klase ir `>50K`; pašreizējā testa precizitāte ir 80,9%, salīdzinot ar 75,9% bāzes līnijai.

## Palaišana

Nepieciešams Python 3.10 vai jaunāks un `scikit-learn` un `numpy` bibliotēkas (`numpy` automātiski instalējas kopā ar `scikit-learn`). Windows PowerShell no projekta mapes:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install scikit-learn
python 01_tirisana.py
python 02_modelis.py
```

Pirmais skripts lasa tikai `dati/adult.data` un izveido vai pārraksta `tirs.csv`. Otrais skripts jāpalaiž pēc pirmā.
