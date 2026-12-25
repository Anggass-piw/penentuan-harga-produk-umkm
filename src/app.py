"""Aplikasi penentuan harga produk UMKM: HPP, BEP, dan simulasi elastisitas."""
import sys
from pathlib import Path
from flask import Flask, jsonify, request

sys.path.insert(0, str(Path(__file__).parent))
from hpp_calculator import load_costs, hpp_per_unit
from bep_analysis import bep_with_actual
from elasticity_pricing import optimal_price

app = Flask(__name__)


def analyze_product(produk=None, elastisitas=-1.8, target_laba=0.0):
    df = load_costs()
    rows = df if produk is None else df[df["produk"].str.lower() == produk.lower()]
    results = []
    for _, row in rows.iterrows():
        h = hpp_per_unit(row)
        b = bep_with_actual(row["harga_jual"], h["biaya_variabel_unit"], h["biaya_tetap_bulanan"], row["target_penjualan_unit"], target_laba)
        e = optimal_price(row["harga_jual"], h["biaya_variabel_unit"], elastisitas, row["target_penjualan_unit"], h["biaya_tetap_bulanan"])
        results.append({"produk": h["produk"], "hpp_unit": h["hpp_unit"], "margin_pct": h["margin_pct"], "bep": b,
                        "harga": {k: v for k, v in e.items() if not k.startswith("kurva")}})
    return results


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/produk")
def produk():
    return jsonify({"produk": analyze_product()})


@app.post("/simulasi")
def simulasi():
    data = request.get_json(silent=True) or {}
    return jsonify({"hasil": analyze_product(data.get("produk"), float(data.get("elastisitas", -1.8)), float(data.get("target_laba", 0)))})


if __name__ == "__main__":
    for r in analyze_product():
        print(f"{r['produk']}: HPP Rp {r['hpp_unit']:,.0f}/unit | margin {r['margin_pct']}% | BEP {r['bep']['bep_unit_bulan']} unit/bulan | harga optimal Rp {r['harga']['harga_optimal']:,.0f}".replace(",", "."))
