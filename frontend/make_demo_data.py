"""Regenerates frontend/demo_data.json from the trained models (real model outputs on synthetic employees).
Run from the project root:  python frontend/make_demo_data.py && python frontend/build.py"""
import sys, json; sys.path.insert(0, "src"); sys.path.insert(0, ".")
from app import core
from generate_data import generate
b = core.load_bundle("models/model.joblib"); sv = core.load_bundle("models/survival.joblib")
df = generate(n=160, seed=11).drop(columns="attrition").reset_index(drop=True)
res = core.predict_frame(b, df); curves = sv.risk_curve(df); emps = []
for i, (r, c) in enumerate(zip(res, curves)):
    f = {k: (v.item() if hasattr(v, "item") else v) for k, v in df.iloc[i].to_dict().items()}
    for k in ["age", "job_level", "satisfaction", "performance", "years_since_promotion", "training_hours"]: f[k] = int(f[k])
    for d in r["drivers"]: d["impact"] = round(float(d["impact"]), 4)
    emps.append({"id": i + 1, "external_id": f"E{i+1:04d}", **f, "pred": {k: r[k] for k in ["risk", "band", "flagged", "model_version", "drivers", "recommendations"]}, "curve": [round(float(x), 4) for x in c]})
card = {"version": b["version"], "threshold": b["threshold"], "band_cuts": b["band_cuts"], "metrics": b["metrics"], "features": core.FEATURES}
json.dump({"model": card, "employees": emps}, open("frontend/demo_data.json", "w"), separators=(",", ":")); print("wrote", len(emps), "employees")
