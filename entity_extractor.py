import re

CROPS = (
    "tomato",
    "rice",
    "wheat",
    "maize",
    "cotton",
    "potato",
    "sugarcane",
)


def extract_entities(text: str) -> dict:
    value = text.lower()
    entities = {}

    for crop in CROPS:
        if re.search(rf"\b{crop}\b", value):
            entities["crop"] = crop
            break

    moisture_patterns = (
        r"(?:soil moisture|moisture)\s*(?:is|of|:|=)?\s*(-?\d+(?:\.\d+)?)\s*%?",
        r"(-?\d+(?:\.\d+)?)\s*%\s*(?:soil moisture|moisture)",
    )
    for pattern in moisture_patterns:
        match = re.search(pattern, value)
        if match:
            entities["soil_moisture"] = float(match.group(1))
            break

    area_match = re.search(r"(-?\d+(?:\.\d+)?)\s*acres?\b", value)
    if area_match:
        entities["area_acres"] = float(area_match.group(1))

    if any(term in value for term in ("no rain", "clear", "sunny")):
        entities["forecast"] = "clear"
    elif any(term in value for term in ("rain tomorrow", "rain expected", "rain forecast", "rainy", "rainfall")) or re.search(r"\brain\b", value):
        entities["forecast"] = "rain"

    return entities
