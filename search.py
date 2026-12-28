# Поиск свежих постов в Threads по словам (только чтение). Печатает JSON-строки FOUND {...}
import json, os, sys, urllib.error, urllib.parse, urllib.request
import th_token
TOKEN = th_token.get()
QS = [q.strip() for q in os.environ.get("QUERIES", "amoCRM|CRM|отдел продаж|менеджеры по продажам|заявки теряются").split("|") if q.strip()]
seen = set()
for q in QS:
    p = {"q": q, "search_type": "RECENT", "fields": "id,text,permalink,username,timestamp,media_type", "limit": 25, "access_token": TOKEN}
    try:
        with urllib.request.urlopen("https://graph.threads.net/v1.0/keyword_search?" + urllib.parse.urlencode(p), timeout=30) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        print("ERR", q, e.code, e.read().decode()[:300]); continue
    print("Q", q, len(d.get("data", [])))
    for x in d.get("data", []):
        if x["id"] in seen: continue
        seen.add(x["id"]); x["q"] = q
        print("FOUND", json.dumps(x, ensure_ascii=False))
