import json
from urllib.request import Request, urlopen

print("Type your message, or 'exit' to quit.")

while True:
    query = input("\nYou: ").strip()
    if query.lower() == "exit":
        break
    if not query:
        continue

    request = Request(
        "http://127.0.0.1:8000/chat",
        data=json.dumps({"query": query}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urlopen(request) as reply:
        print("Bot:", json.load(reply)["response"])
