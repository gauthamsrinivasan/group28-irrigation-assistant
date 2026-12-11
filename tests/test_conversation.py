from dialogue_manager import DialogueManager


def test_multiturn():
    b=DialogueManager()
    assert "field area" in b.handle_message("Plan irrigation for tomato").lower()
    assert "soil moisture" in b.handle_message("2 acres").lower()
    assert "forecast" in b.handle_message("soil moisture is 24%").lower()
    assert "Illustrative recommendation" in b.handle_message("clear weather")
def test_correction():
    b=DialogueManager()
    for msg in ["Plan tomato irrigation","2 acres","soil moisture is 24%","clear weather"]: b.handle_message(msg)
    assert "42.0%" in b.handle_message("Correction: soil moisture is 42%")
def test_reset():
    b=DialogueManager(); b.handle_message("tomato"); b.handle_message("2 acres")
    b.handle_message("start over"); assert b.state=={}


def test_ambiguous_number_requests_acres_after_crop():
    b = DialogueManager()
    b.handle_message("Plan irrigation for tomato")

    assert "include acres" in b.handle_message("50").lower()
    assert "area_acres" not in b.state


def test_number_without_crop_asks_for_crop_first():
    b = DialogueManager()

    assert "which crop" in b.handle_message("50").lower()
    assert "area_acres" not in b.state


def test_explanation_and_invalid_area():
    b = DialogueManager()
    for message in (
        "Plan irrigation for tomato",
        "2 acres",
        "24% soil moisture",
        "No rain, clear weather",
        "Correction: soil moisture is 42%",
    ):
        response = b.handle_message(message)

    assert "Forecast: clear" in response
    explanation = b.handle_message("Why did you recommend that?")
    assert "**Why this recommendation?**" in explanation
    assert "- Field area: 2 acres" in explanation
    assert "- Current soil moisture: 42%" in explanation
    assert "- Illustrative crop moisture threshold: 35%" in explanation
    assert "7 percentage points above" in explanation

    invalid_area = b.handle_message("-2 acres")
    assert "greater than zero acres" in invalid_area
