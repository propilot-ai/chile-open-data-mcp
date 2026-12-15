#!/usr/bin/env python3
"""Quickstart: Query live verified public data from Propilot REST API (no API key required)."""

import json
import time
import urllib.parse
import urllib.request

BASE = "https://propilot.ai"


def get_json(path: str, params: dict | None = None, retries: int = 3) -> dict:
    query = f"?{urllib.parse.urlencode(params)}" if params else ""
    req = urllib.request.Request(
        f"{BASE}{path}{query}",
        headers={"User-Agent": "rielx-python-quickstart/1.0", "Accept": "application/json"},
    )
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(0.6)
    raise RuntimeError("unreachable")


def main() -> None:
    # 1. CNE Fuel Prices in Ñuñoa (Gasolina 93)
    fuels = get_json("/api/cl/fuels", {"comuna": "nunoa", "fuel": "93", "limit": 5})
    print("=== Cheapest Gasolina 93 in Ñuñoa (CNE Bencina en Línea) ===")
    for row in fuels["data"]["rows"][:3]:
        print(f"  {row['brand']} | {row['address']} | {row['price_clp']} CLP/L")
    print(f"  Source: {fuels['provenance'][0]['publisher']} ({fuels['meta']['dataset_version']})\n")

    # 2. MINEDUC MiFuturo Career Wages (Medicina)
    careers = get_json("/api/cl/education/careers", {"q": "Medicina", "exact": "true", "limit": 3})
    print("=== University Career Wages: Medicina (MINEDUC MiFuturo) ===")
    for row in careers["data"]["rows"][:3]:
        print(f"  {row['institution']} | Y5 median income: {row.get('income_y5_median_clp')} CLP | Tuition: {row.get('tuition_clp')} CLP")
    print(f"  Source: {careers['provenance'][0]['publisher']} ({careers['meta']['dataset_version']})\n")

    # 3. FONASA PAD Fixed Copays
    pad = get_json("/api/cl/health-insurance/pad", {"limit": 3})
    print("=== FONASA Bonos PAD Fixed Copays ===")
    for row in pad["data"]["rows"][:3]:
        print(f"  [{row['codigo_pad']}] {row['nombre_pad']} | Total: {row['valor_total_clp']} CLP | Copay: {row['copago_clp']} CLP")
    print(f"  Source: {pad['provenance'][0]['publisher']} ({pad['meta']['dataset_version']})")


if __name__ == "__main__":
    main()
