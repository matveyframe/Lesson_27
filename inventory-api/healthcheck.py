import urllib.request

try:
    urllib.request.urlopen("http://localhost:3000/health", timeout=5)
    print("app is available")
except Exception as e:
    print("app is unavailable")
