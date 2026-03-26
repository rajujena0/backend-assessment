from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

FLASK_URL = "http://mock-server:5000"

@app.post("/api/ingest")
def ingest():
    page = 1
    limit = 10
    total_processed = 0

    while True:
        res = requests.get(f"{FLASK_URL}/api/customers?page={page}&limit={limit}")
        data = res.json()

        customers = data.get("data", [])
        if not customers:
            break

        total_processed += len(customers)
        page += 1

    return {"status": "success", "records_processed": total_processed}

@app.get("/api/customers")
def get_customers():
    return {"message": "Implement DB fetch here"}

@app.get("/api/customers/{cid}")
def get_customer(cid: str):
    return {"message": f"Fetch customer {cid} from DB"}
