# api/merchant.py
from flask import Flask, jsonify
import os, json, pathlib

app = Flask(__name__)

# local helper file (only used if env var not set)
DATA_DIR = pathlib.Path(__file__).resolve().parent.parent / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)
DATA_FILE = DATA_DIR / "merchant.json"

def read_local():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text())
        except:
            pass
    return {"merchant": ""}

@app.route("/", methods=["GET"])
def get_merchant():
    # priority: environment variable (recommended in production)
    merchant = os.environ.get("EASYPAISA_MERCHANT")
    if merchant:
        return jsonify({"merchant": merchant})
    # fallback to local file (works locally; on Vercel prefer env var)
    return jsonify(read_local())