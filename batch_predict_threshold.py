# batch_predict_threshold.py
import pandas as pd
from basic_drift_no_torch import predict_alert

# config
INPUT = "historical_windows.csv"
OUT_ALL = "predicted_alerts.jsonl"
OUT_HIGH = "predicted_alerts_high.jsonl"
THRESHOLD = 0.25   # your alert threshold (tune this)

df = pd.read_csv(INPUT)
all_alerts = []
high_alerts = []

for _, r in df.iterrows():
    window_text = str(r.get("window_text",""))
    skipped = float(r.get("skipped_approvals_delta", 0))
    emerg = int(r.get("emergency_without_CAB_count", 0))
    after = float(r.get("after_hours_critical_delta", 0))
    out = predict_alert(window_text, skipped, emerg, after)
    rec = {"window_id": r.get("window_id"), "window_text": window_text, **out}
    all_alerts.append(rec)
    if out["drift_score"] >= THRESHOLD:
        high_alerts.append(rec)

# save
pd.DataFrame(all_alerts).to_json(OUT_ALL, orient="records", lines=True)
pd.DataFrame(high_alerts).to_json(OUT_HIGH, orient="records", lines=True)
print(f"Wrote {len(all_alerts)} alerts to {OUT_ALL}")
print(f"Wrote {len(high_alerts)} high-severity alerts to {OUT_HIGH}")
