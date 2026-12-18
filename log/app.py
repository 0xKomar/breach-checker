from datetime import datetime, timezone

from flask import Flask, Response, jsonify, request
from prometheus_client import Counter, CONTENT_TYPE_LATEST, generate_latest

app = Flask(__name__)

# Osobny licznik dla wyników found=true i found=false.
log_attempts = Counter(
    "log_attempts",
    "Liczba zarejestrowanych prób sprawdzenia",
    ["found"],
)


@app.post("/log")
def log_attempt():
    data = request.get_json(silent=True) or {}

    # Usługa zapisuje najwyżej pięć pierwszych znaków skrótu.
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "hash_prefix": str(data.get("hash_prefix", ""))[:5],
        "found": bool(data.get("found")),
    }

    print(f"log: {entry}", flush=True)

    # Prometheus otrzyma etykietę "true" albo "false".
    found_label = "true" if entry["found"] else "false"
    log_attempts.labels(found=found_label).inc()

    return jsonify({"status": "logged"}), 201


@app.get("/health")
def health():
    return jsonify({"status": "ok"})


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), content_type=CONTENT_TYPE_LATEST)