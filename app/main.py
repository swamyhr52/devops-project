from fastapi import FastAPI
from prometheus_client import Counter, make_asgi_app

app = FastAPI()
REQUESTS = Counter("app_requests_total", "Requests to the home page")
app.mount("/metrics", make_asgi_app())


@app.get("/")
def home():
    REQUESTS.inc()
    return {"message": "Hello from my DevOps project"}


@app.get("/health")
def health():
    return {"status": "ok"}
