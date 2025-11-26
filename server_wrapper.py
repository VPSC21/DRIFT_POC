# server_wrapper.py
from flask import Flask, request, jsonify, Response
import combined_drift_engine as cde  # uses your existing code

app = Flask(__name__)

@app.route("/", methods=["GET"])
def index():
    # Simple human-readable index so GET / doesn't 404
    return (
        "<h3>Governance Drift Engine</h3>"
        "<p>POST JSON to <code>/analyze</code></p>"
        "<pre>{'window_text':'...', 'skipped':12, 'emergency':6, 'after_hours':10}</pre>"
    )

@app.route("/health", methods=["GET"])
def health():
    # Simple healthcheck for monitoring
    return jsonify({"status": "ok", "service": "combined_drift_engine"}), 200

# optional: handle favicon requests (prevents 404 noise for /favicon.ico)
@app.route("/favicon.ico")
def favicon():
    return Response(status=204)  # no content

@app.route("/analyze", methods=["POST"])
def analyze():
    """
    POST JSON:
    {
      "window_text": "text...",
      "skipped": 12,
      "emergency": 6,
      "after_hours": 10
    }
    """
    payload = request.get_json(force=True)
    window_text = payload.get("window_text", "")
    skipped = float(payload.get("skipped", 0))
    emergency = float(payload.get("emergency", 0))
    after_hours = float(payload.get("after_hours", 0))

    try:
        result = cde.analyze_governance_window(window_text, skipped, emergency, after_hours)
        return jsonify(result)
    except Exception as e:
        app.logger.exception("analyze failed")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Bind to 127.0.0.1 for local-only access
    app.run(host="127.0.0.1", port=5000, debug=False)
