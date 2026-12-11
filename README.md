# Group 28 – Irrigation Scheduling Assistant
BITS Pilani WILP | Conversational AI | Assignment 1 – Phase I

## Approach
Rule-based conversational system with intent detection, entity extraction, dialogue state management and a deterministic irrigation recommendation engine. No external LLM dependency for Phase I.

## Scope note
Educational prototype only. Thresholds are illustrative synthetic parameters, not validated agronomic advice. No live weather service or physical irrigation control is connected.

## Run locally (Python 3.10+)
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Run tests: `pytest -q`

## Demo conversation
1. Plan irrigation for my tomato field
2. The field is 2 acres
3. Soil moisture is 24%
4. No rain, clear weather
5. Correction: soil moisture is 42%
6. Why did you recommend that?
7. Start over

## Suggested ownership (confirm with all members)
- Parvadhavarthni: intent_detector.py and entity_extractor.py
- Gautham: dialogue_manager.py and integration
- Puja Sai: irrigation_engine.py and data/
- Visali: app.py, UI validation and test evidence

Each person should commit their own work from their own GitHub account. See docs/TEAM_GITHUB_WORKFLOW.md.

## Phase I release tag
After final tests: `git tag assignment-1` then `git push origin assignment-1`.
