"""Deterministic illustrative rules; not validated agronomic advice."""
THRESHOLDS={"tomato":35.0,"rice":45.0,"wheat":30.0,"maize":32.0,"cotton":30.0,"potato":38.0,"sugarcane":40.0}
def recommend_irrigation(crop, area_acres, soil_moisture, forecast):
    if crop not in THRESHOLDS: raise ValueError("Unsupported crop. Choose tomato, rice, wheat, maize, cotton, potato or sugarcane.")
    if area_acres <= 0: raise ValueError("Field area must be greater than zero acres.")
    if not 0 <= soil_moisture <= 100: raise ValueError("Soil moisture must be between 0 and 100 percent.")
    if forecast not in ("rain","clear"): raise ValueError("Forecast must be rain or clear.")
    threshold=THRESHOLDS[crop]
    if forecast=="rain":
        return {"decision":"Defer and reassess","window":"Reassess after the forecast period","reason":"The mock forecast indicates rain; take a fresh soil-moisture reading before deciding."}
    if soil_moisture < threshold:
        return {"decision":"Irrigation may be needed","window":"Consider a near-term irrigation check","reason":f"Soil moisture ({soil_moisture:.1f}%) is below the illustrative {crop} threshold ({threshold:.1f}%)."}
    return {"decision":"No immediate irrigation suggested","window":"Recheck soil moisture later","reason":f"Soil moisture ({soil_moisture:.1f}%) is at or above the illustrative {crop} threshold ({threshold:.1f}%)."}
