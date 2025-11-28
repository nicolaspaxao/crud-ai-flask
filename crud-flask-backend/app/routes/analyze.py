from app import db
from app.models import Analysis
from app.tasks import process_pdf_task
from flask import Blueprint, jsonify, request
from flask_jwt_extended import get_jwt_identity, jwt_required

analyze_bp = Blueprint("analyze", __name__)


@analyze_bp.route("/upload", methods=["POST"])
@jwt_required()
def upload_pdf():
    user_id = get_jwt_identity()
    if "file" not in request.files:
        return jsonify({"msg": "no file"}), 400

    f = request.files["file"]
    filename = f.filename
    # Save to /tmp or S3 in production
    save_path = f"/tmp/{filename}"
    f.save(save_path)

    analysis = Analysis(user_id=user_id, filename=filename, status="queued")
    db.session.add(analysis)
    db.session.commit()

    # enqueue task
    process_pdf_task.delay(analysis.id, save_path)

    return jsonify({"analysis_id": analysis.id}), 202


@analyze_bp.route("/status/<int:id>", methods=["GET"])
@jwt_required()
def status(id):
    analysis = Analysis.query.get_or_404(id)
    return jsonify(
        {"id": analysis.id, "status": analysis.status, "summary": analysis.summary}
    ), 200
