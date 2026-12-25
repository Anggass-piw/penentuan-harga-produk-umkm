"""Optimasi harga berbasis elastisitas permintaan (konstan) untuk UMKM."""
import numpy as np


def optimal_price(harga_sekarang, biaya_variabel, elastisitas=-1.8, permintaan_sekarang=500, biaya_tetap=0.0):
    """Model permintaan Q = Q0 * (P/P0)^e. Jika e < -1, harga optimal = MC * e / (1 + e)."""
    e = float(elastisitas)
    def demand(p):
        return max(1.0, permintaan_sekarang * (p / harga_sekarang) ** e)
    def profit(p):
        return (p - biaya_variabel) * demand(p) - biaya_tetap
    if e < -1:
        rekomendasi = biaya_variabel * e / (1 + e)
    else:
        rekomendasi = harga_sekarang * 1.25
    kandidat = np.unique(np.round(np.concatenate([np.linspace(biaya_variabel * 1.05, harga_sekarang * 2.2, 200), [rekomendasi]])).astype(float))
    best = max(kandidat, key=profit)
    return {"harga_sekarang": harga_sekarang, "elastisitas": e, "harga_optimal": round(float(best), 0),
            "harga_formula": round(float(rekomendasi), 0),
            "laba_sekarang": round(float(profit(harga_sekarang)), 0), "laba_optimal": round(float(profit(best)), 0),
            "kenaikan_laba_pct": round(float((profit(best) - profit(harga_sekarang)) / max(abs(profit(harga_sekarang)), 1e-9) * 100), 1),
            "permintaan_optimal": round(demand(best), 1),
            "kurva_harga": kandidat, "kurva_laba": np.array([profit(p) for p in kandidat])}


if __name__ == "__main__":
    print({k: v for k, v in optimal_price(18000, 9500, -1.8, 500, 4500000).items() if not k.startswith("kurva")})
