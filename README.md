# penentuan-harga-produk-umkm

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Ekonomi%20%26%20UMKM-EC4899?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Kalkulator harga produk UMKM: HPP per unit, analisis BEP dan target laba, optimasi harga berbasis elastisitas, dan API Flask.

![Preview penentuan-harga-produk-umkm](assets/preview.png)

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

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
