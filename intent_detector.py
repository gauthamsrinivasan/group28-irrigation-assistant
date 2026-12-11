import re
PATTERNS = {
 "reset":[r"\b(start over|new conversation|reset|clear chat)\b"],
 "explain":[r"\b(why|explain|reason|how did you decide)\b"],
 "status":[r"\b(what do you know|my details|current details|summary)\b"],
 "correction":[r"\b(correct(?:ion)?|actually|instead|change|update)\b"],
 "weather_update":[r"\b(rain|rainfall|weather|forecast)\b"],
 "create_plan":[r"\b(plan|schedule|irrigat|watering|water my)\b"],
}
def detect_intent(text):
    s=text.lower()
    for intent in ("reset","explain","status","correction","weather_update","create_plan"):
        if any(re.search(p,s) for p in PATTERNS[intent]):
            return intent
    return "provide_information"
