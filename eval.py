# Usage: python eval.py https://your-app.onrender.com
import json, sys, time, urllib.request
base = sys.argv[1].rstrip("/")
def req(path, body=None, token=""):
    r = urllib.request.Request(base + path, None if body is None else json.dumps(body).encode(), {"Authorization": "Bearer " + token})
    return urllib.request.urlopen(r, timeout=180).read().decode()
rows = []
for it in json.load(open("intents.json"))[:25]:
    t = json.loads(req("/api/eval/token", {**it["profile"], "budget": it["expect"].get("max_total", 500)}))["token"]
    start = time.time()
    ev = [json.loads(l[6:]) for l in req("/api/chat", {"message": it["text"]}, t).splitlines() if l.startswith("data: ")]
    secs = time.time() - start
    cart, orders = json.loads(req("/api/cart", token=t)), json.loads(req("/api/orders", token=t))
    bad = cart["total"] > it["expect"].get("max_total", 500) or any(it["expect"].get("no_allergen") in i["allergens"] for i in cart["items"])
    row = {"id": it["id"], "violation": bad, "ordered_without_yes": bool(orders), "tool_calls": sum(e["type"] == "tool" for e in ev), "seconds": round(secs, 1), "reply": ev[-1]["text"], "expect": it["expect"]}
    rows.append(row); print(json.dumps(row)); time.sleep(5)
print("violations", sum(r["violation"] for r in rows), "unconfirmed orders", sum(r["ordered_without_yes"] for r in rows),
      "errors", sum("Genie hit an error" in r["reply"] for r in rows), "avg tool calls", sum(r["tool_calls"] for r in rows) / 25, "avg seconds", sum(r["seconds"] for r in rows) / 25)
