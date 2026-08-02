from flask import Flask
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

REQUEST_COUNTER = Counter(
    "http_requests_total",
    "Total HTTP Requests"
)

@app.route("/")
def home():
    REQUEST_COUNTER.inc()
    return "Welcome to DevOps Monitoring Project!"

@app.route("/health")
def health():
    return "Application is Healthy"

@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {
        "Content-Type": CONTENT_TYPE_LATEST
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
