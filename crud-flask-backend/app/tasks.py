from celery import Celery

from app import create_app, db
from app.models import Analysis
from app.services.ai_service import generate_summary_from_file

flask_app = create_app()
celery = Celery(__name__, broker=flask_app.config["CELERY_BROKER_URL"])
celery.conf.update(result_backend=flask_app.config["CELERY_RESULT_BACKEND"])


@celery.task(bind=True)
def process_pdf_task(self, analysis_id, file_path):
    with flask_app.app_context():
        analysis = Analysis.query.get(analysis_id)
        if not analysis:
            return
        analysis.status = "processing"
        db.session.commit()

        try:
            summary = generate_summary_from_file(file_path)
            analysis.summary = summary
            analysis.status = "done"
            db.session.commit()
        except Exception as e:
            analysis.status = "error"
            db.session.commit()
            raise e
