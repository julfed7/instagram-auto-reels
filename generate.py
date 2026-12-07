
import os
import json
import urllib.request

BASE = "https://api.digen.ai/v2/gateway/agent/openapi/v1"
KEY = os.environ["DIGEN_API_KEY"]

def get(path):
    req = urllib.request.Request(
        BASE + path,
        headers={"Authorization": f"Bearer {KEY}"}
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())

print("SHORTS MAKER DETAILS")
print(json.dumps(get("/skills/270"), ensure_ascii=False, indent=2))

print("\nSKILL LIST")
print(json.dumps(get("/skills"), ensure_ascii=False, indent=2))
