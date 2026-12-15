import json
from pathlib import Path

CATALOGUE_FILE = Path(__file__).resolve().parent.parent / "data" / "catalogue.json"


def load_catalogue(path: Path = CATALOGUE_FILE) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def find_products(profile: dict, shop: dict, catalogue: dict = None) -> list:
    if catalogue is None:
        catalogue = load_catalogue()

    if catalogue["shop"]["id"] != shop["id"]:
        return []

    size = profile.get("size")
    budget = profile.get("budget")
    width = profile.get("width")

    matches = []
    for product in catalogue["products"]:
        if size is not None and product["stock"].get(str(size), 0) <= 0:
            continue
        if budget is not None and product["price"] > budget:
            continue
        if width is not None and product["width"] != width:
            continue
        matches.append(product)

    return matches



def stock_last_updated(catalogue: dict = None) -> str:
    if catalogue is None:
        catalogue = load_catalogue()
    return catalogue["shop"].get("stock_updated", "unknown")