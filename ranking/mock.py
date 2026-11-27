from ranking.base import Ranker, RankingError

MATCH_FIELDS = ["surface", "cushioning", "use"]
MAX_RESULTS = 3


class MockRanker(Ranker):
    def __init__(self, fail: bool = False):
        self.fail = fail

    def rank_products(self, profile: dict, products: list) -> list:
        if self.fail:
            raise RankingError("Ranking service unavailable")

        scored = []
        for product in products:
            asked = [f for f in MATCH_FIELDS if profile.get(f)]
            matched = [f for f in asked if product[f] == profile[f]]
            missed = [f for f in asked if product[f] != profile[f]]
            scored.append((len(matched), product, matched, missed))

        scored.sort(key=lambda row: (-row[0], row[1]["price"]))

        shortlist = []
        for score, product, matched, missed in scored[:MAX_RESULTS]:
            shortlist.append({
                "product_id": product["id"],
                "reason": build_reason(product, matched),
                "trade_off": build_trade_off(product, missed),
            })
        return shortlist


def build_reason(product: dict, matched: list) -> str:
    if matched:
        details = ", ".join(f"{f}: {product[f]}" for f in matched)
        return f"Matches {details}. {product['description']}"
    return f"In stock in this size and within budget. {product['description']}"


def build_trade_off(product: dict, missed: list) -> str:
    if missed:
        details = ", ".join(f"{f} is {product[f]}" for f in missed)
        return f"Differs from the request: {details}."
    return f"No conflicts with the stated needs. Weighs {product['weight_g']}g."