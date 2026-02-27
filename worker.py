import os
from celery import Celery
from crewai.crew import Crew
from crewai.process import Process
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import verification, analyze_financial_document, investment_analysis, risk_assessment
from database import SessionLocal, DocumentAnalysis
from datetime import datetime

# Initialize Celery app
REDIS_URL = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
celery_app = Celery(
    "financial_analyzer_worker",
    broker=REDIS_URL,
    backend=REDIS_URL
)

# Optional configuration
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)

@celery_app.task(bind=True)
def run_financial_analysis_task(self, query: str, file_path: str, filename: str):
    """
    Background task to run the full CrewAI workflow.
    """
    db = SessionLocal()
    task_id = self.request.id
    
    # Save initial state in DB
    db_doc = db.query(DocumentAnalysis).filter(DocumentAnalysis.task_id == task_id).first()
    if not db_doc:
        db_doc = DocumentAnalysis(
            task_id=task_id,
            filename=filename,
            query=query,
            status="processing"
        )
        db.add(db_doc)
        db.commit()
    else:
        db_doc.status = "processing"
        db.commit()
        
    try:
        # Construct the Crew
        financial_crew = Crew(
            agents=[verifier, financial_analyst, investment_advisor, risk_assessor],
            tasks=[verification, analyze_financial_document, investment_analysis, risk_assessment],
            process=Process.sequential,
            verbose=True
        )
        
        # We pass the file_path into the kickoff inputs so that tools can use it
        result = financial_crew.kickoff(inputs={'query': query, 'file_path': file_path})
        
        # Save results to DB
        db_doc.status = "completed"
        db_doc.result = str(result)
        db_doc.completed_at = datetime.utcnow()
        db.commit()
        
        return {"status": "success", "result": str(result)}
        
    except Exception as e:
        db_doc.status = "failed"
        db_doc.result = str(e)
        db_doc.completed_at = datetime.utcnow()
        db.commit()
        return {"status": "failed", "error": str(e)}
        
    finally:
        db.close()
        # Optionally clean up the file
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass
