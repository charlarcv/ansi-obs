# Frontend service: one page, /checkout, which calls the backend twice.
# There is no OpenTelemetry code here. The tracing is added from outside when it starts.
import requests
from flask import Flask

app = Flask(__name__)
BACKEND = "http://localhost:8081"


@app.route("/checkout")
def checkout():
    price = requests.get(f"{BACKEND}/price", timeout=10).json()
    stock = requests.get(f"{BACKEND}/stock", timeout=10).json()
    return {"order": "ok", "price": price["price"], "in_stock": stock["in_stock"]}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
