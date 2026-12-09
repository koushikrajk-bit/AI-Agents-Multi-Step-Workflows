
from flask import Flask, jsonify
from approval_service import send_approved_draft


def create_app(db_path, sender):
    app = Flask(__name__)

    @app.route("/api/send/<int:draft_id>", methods=["POST"])
    def send_email(draft_id):
        try:
            result = send_approved_draft(
                db_path,
                draft_id,
                sender
            )

            if result["status"] == "BLOCKED":
                return jsonify(result), 403

            if result["status"] == "NOT_FOUND":
                return jsonify(result), 404

            if result["status"] in ("SENT", "ALREADY_SENT", "ALREADY_LOGGED"):
                return jsonify(result), 200

            if result["status"] == "CRM_UNAVAILABLE":
                return jsonify(result), 503

            return jsonify(result), 400

        except Exception:
            return jsonify({
                "status": "ERROR",
                "message": "Unable to process email."
            }), 500

    return app
