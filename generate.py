
import os
import json
import urllib.request

BASE = "https://api.digen.ai/v2/gateway/agent/openapi/v1"
KEY = os.environ["DIGEN_API_KEY"]

req = urllib.request.Request(
    BASE + "/skills",
    headers={"Authorization": f"Bearer {KEY}"}
)

print("Checking Digen skills...")

with urllib.request.urlopen(req, timeout=60) as response:
    data = json.loads(response.read())

for section in ("builtin", "space"):
    print(f"\n===== {section.upper()} =====")
    for skill in data.get(section, []):
        print(json.dumps({
            "id": skill.get("id"),
            "name": skill.get("name"),
            "display_name": skill.get("display_name"),
            "enabled": skill.get("enabled")
        }, ensure_ascii=False))

print("\nTotal skills:", data.get("space_total"))
print("Maximum mounted:", data.get("max_mounted"))
