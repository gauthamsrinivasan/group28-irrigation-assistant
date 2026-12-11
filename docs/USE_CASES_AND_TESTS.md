# Phase I acceptance checklist

## Five conversation scenarios
1. New plan: collect crop and missing field details.
2. Missing information: ask for area, moisture or forecast without losing previous values.
3. Weather adjustment: mock rain forecast defers the illustrative recommendation.
4. Correction: update soil moisture and recalculate.
5. Follow-up: explain the recommendation using current session context.

## Edge cases
- Soil moisture below 0 or above 100.
- Field area zero or negative.
- Unsupported crop.
- Reset clears context.

## Record actual results after execution
| ID | Input | Expected | Actual | Pass/Fail | Evidence |
|---|---|---|---|---|---|
| T1 | Valid complete details | Recommendation | Passed | Pass | `test_multiturn` |
| T2 | Missing moisture | Clarifying question | Asked for soil moisture | Pass | `test_multiturn` |
| T3 | Rain forecast | Defer/reassess | Deferred and reassess | Pass | `test_rain_defers` |
| T4 | Correct moisture | Recalculated plan | Recommendation recalculated at 42% | Pass | `test_correction` |
| T5 | Ask why | Explanation | Dedicated threshold explanation returned | Pass | `test_explanation_and_invalid_area` |
| T6 | Moisture -1 / 101 | Validation error | Both values rejected | Pass | `test_invalid_moisture` |
| T7 | Area 0 | Validation error | Rejected | Pass | `test_zero_area` |
| T8 | Unknown crop | Validation error | Rejected | Pass | `test_unknown_crop` |
| T9 | Bare `50` after crop prompt | Ask for area in acres | Asked user to include acres | Pass | `test_ambiguous_number_requests_acres_after_crop` |
| T10 | Bare `50` before crop provided | Ask for crop | Asked for crop first | Pass | `test_number_without_crop_asks_for_crop_first` |
| T11 | `-2 acres` | Reject invalid area | Rejected with greater-than-zero validation | Pass | `test_explanation_and_invalid_area` |
