from flask import Flask, jsonify, request

app = Flask(__name__)

# sample json data of a basket of etfs
HOLDINGS = {
    "ETF_A": {"AAPL": 0.30, "MSFT": 0.25, "NVDA": 0.20, "JPM": 0.25},
    "ETF_B": {"MSFT": 0.10, "XOM": 0.40, "JPM": 0.30, "CVX": 0.20},
}

@app.route("/")
def hello_world():
    return "<p> HOME PAGE PLACEHOLDER <p>"

@app.route("/healthz")
def healthz():
    return {"status" : "ok"}

@app.route("/exposure", methods=["POST"])
def exposure():
    portfolio= request.get_json(silent=True) or {}
    unknown = [t for t in portfolio if t not in HOLDINGS]
    if not portfolio or unknown:
        return {"error": "bad input", "unknown": unknown}, 400
    result = {}
    for etf, weight in portfolio.items():
        for stock, w in HOLDINGS[etf].items():
            result[stock] = result.get(stock, 0) + weight * w
    ranked = sorted(result.items(), key=lambda kv: kv[1], reverse=True)
    return jsonify([{"ticker": t, "weight": round(w,4)} for t, w in ranked])
