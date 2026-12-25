"""Perhitungan Harga Pokok Produksi (HPP) per unit untuk produk UMKM."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_costs(path=ROOT / "data/cost_template.csv"):
    return pd.read_csv(path)


def hpp_per_unit(row):
    variable = float(row["bahan_baku_per_unit"] + row["kemasan_per_unit"] + row["tenaga_kerja_per_unit"])
    overhead_unit = float(row["overhead_bulanan"]) / max(float(row["target_penjualan_unit"]), 1.0)
    hpp = variable + overhead_unit
    return {"produk": row["produk"], "biaya_variabel_unit": round(variable, 0), "biaya_tetap_bulanan": float(row["overhead_bulanan"]),
            "overhead_per_unit": round(overhead_unit, 0), "hpp_unit": round(hpp, 0), "harga_jual": float(row["harga_jual"]),
            "margin_per_unit": round(float(row["harga_jual"]) - hpp, 0),
            "margin_pct": round((float(row["harga_jual"]) - hpp) / float(row["harga_jual"]) * 100, 1)}


def all_products():
    return pd.DataFrame([hpp_per_unit(r) for _, r in load_costs().iterrows()])


if __name__ == "__main__":
    print(all_products().to_string(index=False))
