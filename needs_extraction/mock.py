import re
from needs_extraction.base import NeedsExtractor

KEYWORDS = {
    "surface": {"trail": ["trail", "mud", "off-road"], "road": ["road", "pavement", "treadmill"]},
    "cushioning": {"soft": ["soft", "cushioned", "plush"], "firm": ["firm", "responsive"],
                   "medium": ["medium", "balanced"]},
    "width": {"wide": ["wide", "broad"], "narrow": ["narrow"]},
    "use": {"racing": ["race", "racing", "fast"], "long runs": ["marathon", "long run", "long runs"],
            "daily training": ["daily", "everyday", "beginner"]},
}
SIZE_PATTERN = re.compile(r"size\s*(\d{1,2}(?:\.5)?)")
BUDGET_PATTERN = re.compile(r"(?:€|budget\D{0,8}|under\D{0,3}|up to\D{0,3})(\d{2,3})")


class MockNeedsExtractor(NeedsExtractor):
    def extract_needs(self, notes: str) -> dict:
        text = notes.lower()
        profile = {"size": None, "budget": None, "width": None,
                   "surface": None, "cushioning": None, "use": None}

        size_match = SIZE_PATTERN.search(text)
        if size_match:
            profile["size"] = size_match.group(1)

        budget_match = BUDGET_PATTERN.search(text)
        if budget_match:
            profile["budget"] = int(budget_match.group(1))

        for field, options in KEYWORDS.items():
            for value, words in options.items():
                if any(re.search(rf"\b{re.escape(w)}\b", text) for w in words):
                    profile[field] = value
                    break

        return profile
