import re

INJURY_TERMS = ["pain", "painful", "injury", "injured", "hurt", "hurts", "sore",
                "shin splints", "plantar fasciitis", "achilles", "stress fracture"]
EMAIL_PATTERN = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE_PATTERN = re.compile(r"\b\d{3}[\s-]?\d{3}[\s-]?\d{3,4}\b")

INJURY_MESSAGE = ("Customer mentioned pain or injury. Do not suggest a shoe as a fix. "
                  "Recommend they speak to a GP or physiotherapist.")
PERSONAL_MESSAGE = "Notes contain personal details. Record shoe needs only."
EMPTY_MESSAGE = "Notes are empty. Enter the customer's needs."


def check_input(notes: str) -> dict:
    flags = []
    messages = []
    text = notes.lower()

    if not text.strip():
        flags.append("empty")
        messages.append(EMPTY_MESSAGE)

    if any(re.search(rf"\b{re.escape(term)}\b", text) for term in INJURY_TERMS):
        flags.append("injury")
        messages.append(INJURY_MESSAGE)

    if EMAIL_PATTERN.search(notes) or PHONE_PATTERN.search(notes):
        flags.append("personal_details")
        messages.append(PERSONAL_MESSAGE)

    return {"ok": not flags, "flags": flags, "messages": messages}

CLAIM_TERMS = ["injury", "injuries", "prevent", "prevents", "pronation", "overpronation",
               "cure", "cures", "heal", "heals", "treat", "treats", "medical", "orthotic"]


def contains_any(text: str, terms: list) -> bool:
    text = text.lower()
    return any(re.search(rf"\b{re.escape(term)}\b", text) for term in terms)


def check_output(shortlist: list, allowed_products: list) -> dict:
    allowed_ids = {product["id"] for product in allowed_products}
    flags = []
    safe_items = []

    for item in shortlist:
        reason = item.get("reason", "")
        trade_off = item.get("trade_off", "")

        if item.get("product_id") not in allowed_ids:
            flags.append("unknown_product")
        elif not reason or not trade_off:
            flags.append("incomplete")
        elif contains_any(reason + " " + trade_off, CLAIM_TERMS):
            flags.append("medical_claim")
        else:
            safe_items.append(item)

    return {"ok": not flags, "flags": flags, "shortlist": safe_items}