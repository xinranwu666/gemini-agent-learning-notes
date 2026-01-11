import httpx

r = httpx.get(
    "https://generativelanguage.googleapis.com",
    timeout=10
)
print(r.status_code)


