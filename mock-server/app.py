from flask import Flask, jsonify, request
import json, os

app = Flask(__name__)

def load_data():
    path = os.path.join(os.path.dirname(__file__), 'data', 'customers.json')
    with open(path) as f:
        return json.load(f)

customers = load_data()

@app.route('/api/health')
def health():
    return {"status": "ok"}

@app.route('/api/customers')
def get_customers():
    page = int(request.args.get('page', 1))
    limit = int(request.args.get('limit', 10))

    start = (page - 1) * limit
    end = start + limit

    return {
        "data": customers[start:end],
        "total": len(customers),
        "page": page,
        "limit": limit
    }

@app.route('/api/customers/<cid>')
def get_customer(cid):
    for c in customers:
        if c["customer_id"] == cid:
            return c
    return {"error": "Not found"}, 404

app.run(host="0.0.0.0", port=5000)
