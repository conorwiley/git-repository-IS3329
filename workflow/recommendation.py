from catalogue import find_products, stock_last_updated
from event_log import record_event
from needs_extraction import extract_needs, ExtractionError
from ranking import rank_products, RankingError
from safety import check_input, check_output

REQUIRED_FIELDS = ["size", "budget"]
AI_ERROR_MESSAGE = ("The recommendation service is unavailable. The customer's details "
                    "have been kept. Use manual stock search for now.")
POOR_OUTPUT_MESSAGE = ("The AI's suggestions did not pass the safety checks, so none are shown. "
                       "The in-stock shoes below match the size and budget. Choose from these manually.")
FLAG_NAMES = {"unknown_product": "a shoe that is not in the catalogue",
              "incomplete": "a missing reason or trade-off",
              "medical_claim": "a medical or injury claim"}


def build_profile(notes: str) -> dict:
    check = check_input(notes)
    if not check["ok"]:
        record_event({"type": "input_blocked", "flags": check["flags"]})
        return {"status": "blocked", "profile": None, "missing": [], "messages": check["messages"]}

    try:
        profile = extract_needs(notes)
    except ExtractionError as error:
        record_event({"type": "ai_error", "component": "needs_extraction", "error": str(error)})
        return {"status": "ai_error", "profile": None, "missing": [], "messages": [AI_ERROR_MESSAGE]}

    missing = [field for field in REQUIRED_FIELDS if profile.get(field) is None]
    status = "needs_details" if missing else "ok"
    record_event({"type": "profile_built", "status": status, "missing": missing})
    return {"status": status, "profile": profile, "missing": missing, "messages": []}


def removed_message(flags: list) -> str:
    reasons = sorted({FLAG_NAMES.get(flag, flag) for flag in flags})
    count = len(flags)
    noun = "suggestion was" if count == 1 else "suggestions were"
    return f"Safety check: {count} AI {noun} removed because of {' and '.join(reasons)}."


def create_shortlist(profile: dict, shop: dict) -> dict:
    missing = [field for field in REQUIRED_FIELDS if profile.get(field) is None]
    if missing:
        return {"status": "needs_details", "shortlist": [], "missing": missing,
                "messages": ["Add the missing details before searching."]}

    stock_updated = stock_last_updated()
    products = find_products(profile, shop)
    if not products:
        record_event({"type": "no_match", "shop": shop["id"]})
        return {"status": "no_match", "shortlist": [], "stock_updated": stock_updated,
                "messages": ["No in-stock shoes match this size, budget and width. "
                             "Try a different width or a higher budget."]}

    try:
        ranked = rank_products(profile, products)
    except RankingError as error:
        record_event({"type": "ai_error", "component": "ranking", "error": str(error)})
        return {"status": "ai_error", "shortlist": [], "products": products,
                "stock_updated": stock_updated, "messages": [AI_ERROR_MESSAGE]}

    result = check_output(ranked, products)
    if not result["shortlist"]:
        record_event({"type": "output_rejected", "flags": result["flags"]})
        messages = [POOR_OUTPUT_MESSAGE]
        if result["flags"]:
            messages.append(removed_message(result["flags"]))
        return {"status": "ai_poor_output", "shortlist": [], "products": products,
                "flags": result["flags"], "stock_updated": stock_updated, "messages": messages}

    by_id = {product["id"]: product for product in products}
    shortlist = [{**item, **by_id[item["product_id"]]} for item in result["shortlist"]]
    messages = [removed_message(result["flags"])] if result["flags"] else []

    record_event({"type": "shortlist_created", "products": [i["product_id"] for i in shortlist],
                  "flags": result["flags"]})
    return {"status": "ok", "shortlist": shortlist, "flags": result["flags"],
            "ai_generated": True, "stock_updated": stock_updated, "messages": messages}