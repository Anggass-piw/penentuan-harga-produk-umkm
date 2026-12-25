# penentuan-harga-produk-umkm

Kalkulator harga produk UMKM: HPP per unit, analisis BEP dan target laba, optimasi harga berbasis elastisitas, dan API Flask.

## Struktur Proyek

```
penentuan-harga-produk-umkm/
├── .gitignore
├── requirements.txt
├── data/
│   ├── cost_template.csv
├── src/
│   ├── app.py
│   ├── bep_analysis.py
│   ├── elasticity_pricing.py
│   ├── hpp_calculator.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/app.py  # demo CLI; Flask app tersedia sebagai `app`
python src/elasticity_pricing.py
```

Template biaya ada di `data/cost_template.csv`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
