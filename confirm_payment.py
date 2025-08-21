# api/confirm_payment.py
from flask import Flask, request, jsonify
import json, pathlib, datetime

app = Flask(__name__)
DATA_DIR = pathlib.Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
PAYMENTS = DATA_DIR / "payments.json"
if not PAYMENTS.exists():
    PAYMENTS.write_text("[]")

@app.route("/", methods=["POST"])
def confirm():
    data = request.get_json() or {}
    name = data.get("name")
    course = data.get("course")
    amount = data.get("amount")
    tx = data.get("transaction_id")
    if not (name and course and amount):
        return jsonify({"error":"name, course and amount required"}), 400
    arr = json.loads(PAYMENTS.read_text())
    arr.append({
        "name": name,
        "course": course,
        "amount": amount,
        "transaction_id": tx,
        "time": datetime.datetime.utcnow().isoformat()
    })
    PAYMENTS.write_text(json.dumps(arr, indent=2))
    return jsonify({"ok": True})