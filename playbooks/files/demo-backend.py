# Backend service: two pages, /price and /stock.
# STOCK_DELAY_MS makes /stock slow on purpose, so we can find it in a trace.
import os
import time
from flask import Flask

app = Flask(__name__)
STOCK_DELAY_MS = int(os.environ.get("STOCK_DELAY_MS", "20"))


@app.route("/price")
def price():
    time.sleep(0.02)
    return {"price": 49.5}


@app.route("/stock")
def stock():
    time.sleep(STOCK_DELAY_MS / 1000)
    return {"in_stock": True}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8081)
