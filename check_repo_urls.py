import urllib.request
import urllib.error

urls = [
    "https://github.com/hakanakman34-creator/TEST_BOT",
    "https://raw.githubusercontent.com/hakanakman34-creator/TEST_BOT/master/README.md",
    "https://raw.githubusercontent.com/hakanakman34-creator/TEST_BOT/main/README.md"
]

for u in urls:
    try:
        req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req) as resp:
            print(f"[OK {resp.status}] {u}")
    except urllib.error.HTTPError as e:
        print(f"[HTTP {e.code}] {u}")
    except Exception as e:
        print(f"[ERR] {u} -> {e}")
