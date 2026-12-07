
import os
import json
import urllib.request
import urllib.error

API_URL = "https://api.digen.ai/v2/gateway/agent/openapi/v1"
API_KEY = os.environ.get("DIGEN_API_KEY")

if not API_KEY:
    raise RuntimeError("DIGEN_API_KEY is missing")

request = urllib.request.Request(
    f"{API_URL}/conversations?workflow=skill_agent",
    method="POST",
    headers={
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
)

try:
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.loads(response.read().decode("utf-8"))

    conversation_id = result.get("conversation_id")

    if not conversation_id:
        raise RuntimeError(
            f"Conversation ID not found: {result}"
        )

    print("DIGEN API CONNECTION: SUCCESS")
    print("Conversation ID:", conversation_id)

except urllib.error.HTTPError as error:
    print("DIGEN API ERROR:", error.code)
    print(error.read().decode("utf-8"))
    raise
  
