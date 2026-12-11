import re

from entity_extractor import extract_entities
from intent_detector import detect_intent
from irrigation_engine import THRESHOLDS, recommend_irrigation

REQUIRED = ("crop", "area_acres", "soil_moisture", "forecast")


def re_full_number(value: str) -> bool:
    return re.fullmatch(r"-?\d+(?:\.\d+)?", value.strip()) is not None


class DialogueManager:
    def __init__(self):
        self.state = {}

    def _missing_fields(self):
        return [field for field in REQUIRED if field not in self.state]

    def _ask_for_missing_field(self):
        prompts = {
            "crop": (
                "Which crop are you growing? Supported crops: tomato, rice, "
                "wheat, maize, cotton, potato and sugarcane."
            ),
            "area_acres": "What is the field area in acres?",
            "soil_moisture": "What is the current soil moisture percentage (0-100)?",
            "forecast": "What is the mock weather forecast: rain or clear/no rain?",
        }
        missing = self._missing_fields()
        return prompts[missing[0]] if missing else None

    def _explain_recommendation(self, result):
        threshold = THRESHOLDS[self.state["crop"]]
        moisture = self.state["soil_moisture"]
        difference = abs(moisture - threshold)
        moisture_text = format(moisture, "g")
        threshold_text = format(threshold, "g")
        difference_text = format(difference, "g")

        if self.state["forecast"] == "rain":
            rationale = (
                "The mock forecast indicates rain, so the prototype recommends "
                "deferring irrigation and reassessing after the forecast period."
            )
        elif moisture < threshold:
            rationale = (
                f"The current soil moisture is {difference_text} percentage points "
                "below the illustrative threshold. Therefore, the prototype suggests "
                "checking whether irrigation may be needed."
            )
        elif moisture > threshold:
            rationale = (
                f"The current soil moisture is {difference_text} percentage points "
                "above the illustrative threshold. Therefore, the prototype does not "
                "suggest immediate irrigation."
            )
        else:
            rationale = (
                "The current soil moisture is at the illustrative threshold. "
                "Therefore, the prototype does not suggest immediate irrigation."
            )

        return (
            "**Why this recommendation?**\n\n"
            f"- Crop: {self.state['crop']}\n"
            f"- Field area: {format(self.state['area_acres'], 'g')} acres\n"
            f"- Current soil moisture: {moisture_text}%\n"
            f"- Weather forecast: {self.state['forecast']}\n"
            f"- Illustrative crop moisture threshold: {threshold_text}%\n"
            f"- Decision: {result['decision']}\n\n"
            f"{rationale}\n\n"
            "*Note: The threshold is a synthetic demonstration parameter, not a "
            "scientifically validated irrigation recommendation.*"
        )

    def handle_message(self, text):
        intent = detect_intent(text)
        if intent == "reset":
            self.state.clear()
            return "Conversation reset. Which crop are you growing?"

        entities = extract_entities(text)
        self.state.update(entities)

        if intent == "status":
            details = ", ".join(f"{key}={value}" for key, value in self.state.items())
            return "Current details: " + (details or "none yet")

        if "area_acres" in entities and entities["area_acres"] <= 0:
            return (
                "Input validation: Field area must be greater than zero acres. "
                "Please correct the value and try again."
            )
        if "soil_moisture" in entities and not 0 <= entities["soil_moisture"] <= 100:
            return (
                "Input validation: Soil moisture must be between 0 and 100 percent. "
                "Please correct the value and try again."
            )

        cleaned = text.strip().lower()
        if (
            self.state.get("crop")
            and "area_acres" not in self.state
            and "area_acres" not in entities
            and re_full_number(cleaned)
        ):
            return "Please include acres with the field area (for example, '2 acres')."

        missing = self._missing_fields()
        if missing:
            prompt = self._ask_for_missing_field()
            if intent == "explain":
                return f"I need {', '.join(missing)} before explaining a recommendation. {prompt}"
            return prompt

        try:
            result = recommend_irrigation(
                **{field: self.state[field] for field in REQUIRED}
            )
        except ValueError as error:
            return f"Input validation: {error} Please correct the value and try again."

        if intent == "explain":
            return self._explain_recommendation(result)

        return (
            f"**Illustrative recommendation: {result['decision']}**\n\n"
            f"- Crop: {self.state['crop']}\n"
            f"- Area: {self.state['area_acres']} acres\n"
            f"- Soil moisture: {self.state['soil_moisture']}%\n"
            f"- Forecast: {self.state['forecast']}\n"
            f"- Suggested window: {result['window']}\n"
            f"- Reason: {result['reason']}\n\n"
            "You can correct a value, e.g. 'Correction: soil moisture is 42%', "
            "and I will recalculate."
        )
