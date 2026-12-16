"""Minimal receiver for Apify run-completion webhooks.

Run:  APIFY_WEBHOOK_SECRET=... python python_flask_receiver.py
Then set the Actor/task webhook URL to http://<host>:8080/apify?secret=<secret>
"""
import os

from flask import Flask, abort, jsonify, request

app = Flask(__name__)
SECRET = os.environ.get("APIFY_WEBHOOK_SECRET", "")


@app.post("/apify")
def apify_hook():
    if SECRET and request.args.get("secret") != SECRET:
        abort(401)
    event = request.get_json(silent=True) or {}
    run = event.get("resource", {})
    print("run", run.get("id"), "status", run.get("status"), "dataset", run.get("defaultDatasetId"))
    return jsonify(ok=True)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
