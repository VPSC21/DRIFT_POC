import requests
import json

prompt = """
Return JSON ONLY.
Analyze this governance window:

TL approver skipped in 12% of changes.
6 emergency changes without CAB.
After-hours approvals increased by 10%.

Return JSON:
{
 "drift_score": 0-1,
 "root_causes": [],
 "recommended_actions": [],
 "confidence": 0-1
}
"""

resp = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "llama3",    # or "llama3"
        "prompt": prompt
    }
)

print(resp.json()["response"])
