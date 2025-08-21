# api/admin_merchant.py
from flask import Flask, request, jsonify
import os, json, pathlib

app = Flask(__name__)

DATA_DIR = pathlib.Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
DATA_FILE = DATA_DIR / "merchant.json"

ADMIN_KEY = os.environ.get("ADMIN_KEY", "change_this_secret")

@app.route("/", methods=["POST"])
def set_merchant():
    key = request.headers.get("X-ADMIN-KEY", "")
    if key != ADMIN_KEY:
        return jsonify({"error":"unauthorized"}), 401
    data = request.get_json() or {}
    merchant = (data.get("merchant") or "").strip()
    if not merchant:
        return jsonify({"error":"merchant required"}), 400
    # write locally (works locally). On Vercel you should set EASYPAISA_MERCHANT env var
    DATA_FILE.write_text(json.dumps({"merchant": merchant}))
    return jsonify({"ok": True, "merchant": merchant})