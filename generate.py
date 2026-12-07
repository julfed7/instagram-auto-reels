
import os
import json
import urllib.request
import urllib.error

BASE = "https://api.digen.ai/v2/gateway/agent/openapi/v1"
KEY = os.environ["DIGEN_API_KEY"]

def request(url, method="GET", data=None):
    body = json.dumps(data).encode() if data is not None else None
    req = urllib.request.Request(
        url,
        data=body,
        method=method,
        headers={
            "Authorization": f"Bearer {KEY}",
            "Content-Type": "application/json"
        }
    )
    return urllib.request.urlopen(req, timeout=900)

print("Creating Digen conversation...")

with request(
    BASE + "/conversations?workflow=skill_agent",
    "POST",
    {"client_env": {
        "language": "ru-RU",
        "timezone": "Europe/Berlin"
    }}
) as response:
    conversation = json.loads(response.read())

conversation_id = conversation["conversation_id"]
print("Conversation created:", conversation_id)

prompt = """
Создай готовый видеоролик для Instagram Reels.

Тема: саморазвитие.
Идея: маленькие ежедневные действия важнее ожидания
идеальной мотивации.

Требования:
- Вертикальный формат 9:16.
- Продолжительность 10–15 секунд.
- Русский язык.
- Молодой мужчина — виртуальный ведущий.
- Динамичный монтаж.
- Естественная русская речь.
- Русские субтитры.
- Современная графика и визуальные вставки.
- Привлекательный первый кадр.
- Оригинальные визуальные материалы.
- Не использовать чужую музыку и защищённые персонажи.

Используй доступные инструменты генерации видео.
Создай именно готовый видеофайл, а не только сценарий.
Ничего не публикуй в социальных сетях.
"""

print("Sending video generation task...")

with request(
    BASE + "/chat",
    "POST",
    {
        "conversation_id": conversation_id,
        "workflow": "skill_agent",
        "blocks": [{"type": "text", "content": prompt}]
    }
) as response:
    task_id = response.headers.get("X-Task-Id")
    print("Task ID:", task_id)
    stream = response.read().decode("utf-8", errors="replace")

print("Digen task finished. Stream:")
print(stream[-12000:])

print("Retrieving final messages...")

with request(
    BASE + f"/conversations/{conversation_id}/messages?limit=20"
) as response:
    messages = json.loads(response.read())

with open("digen_result.json", "w", encoding="utf-8") as file:
    json.dump(messages, file, ensure_ascii=False, indent=2)

print("Final Digen messages:")
print(json.dumps(messages, ensure_ascii=False, indent=2))

print("GENERATION REQUEST COMPLETED")
