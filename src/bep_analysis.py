"""Analisis Break-Even Point (BEP) unit, rupiah, dan target laba."""
import math


def bep(harga_jual, hpp_variabel, biaya_tetap_bulanan, target_laba=0.0):
    kontribusi = harga_jual - hpp_variabel
    if kontribusi <= 0:
        return {"valid": False, "alasan": "harga jual tidak menutup biaya variabel"}
    bep_unit = biaya_tetap_bulanan / kontribusi
    bep_rp = bep_unit * harga_jual
    target_unit = (biaya_tetap_bulanan + target_laba) / kontribusi
    return {"valid": True, "kontribusi_unit": round(kontribusi, 0), "margin_kontribusi_pct": round(kontribusi / harga_jual * 100, 1),
            "bep_unit_bulan": math.ceil(bep_unit), "bep_rupiah_bulan": round(bep_rp, 0),
            "target_laba_rp": target_laba, "target_unit_bulan": math.ceil(target_unit),
            "margin_of_safety_unit": None}


def bep_with_actual(harga_jual, hpp_variabel, biaya_tetap_bulanan, penjualan_aktual, target_laba=0.0):
    out = bep(harga_jual, hpp_variabel, biaya_tetap_bulanan, target_laba)
    if out["valid"]:
        out["margin_of_safety_unit"] = int(penjualan_aktual - out["bep_unit_bulan"])
        out["margin_of_safety_pct"] = round((penjualan_aktual - out["bep_unit_bulan"]) / max(penjualan_aktual, 1) * 100, 1)
    return out


if __name__ == "__main__":
    print(bep_with_actual(18000, 9500, 4500000, 600))
