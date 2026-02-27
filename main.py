from fastapi import FastAPI, File, UploadFile, Form, HTTPException
import os
import uuid
import asyncio

from worker import run_financial_analysis_task
from database import SessionLocal, DocumentAnalysis

app = FastAPI(title="Financial Document Analyzer", docs_url="/api-docs")

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze")
async def analyze_financial_document(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    """Analyze financial document and provide comprehensive investment recommendations"""
    
    file_id = str(uuid.uuid4())
    file_path = f"data/financial_document_{file_id}.pdf"
    
    try:
        # Ensure data directory exists
        os.makedirs("data", exist_ok=True)
        
        # Save uploaded file
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)
        
        # Validate query
        if query=="" or query is None:
            query = "Analyze this financial document for investment insights"
            
        # Process the financial document with all analysts
        task = run_financial_analysis_task.delay(query=query.strip(), file_path=file_path, filename=file.filename)
        
        return {
            "status": "success",
            "message": "Analysis started in background.",
            "task_id": task.id,
            "query": query,
            "file_processed": file.filename
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing financial document: {str(e)}")

@app.get("/status/{task_id}")
async def get_task_status(task_id: str):
    """Check the status of a background document analysis task"""
    db = SessionLocal()
    try:
        db_doc = db.query(DocumentAnalysis).filter(DocumentAnalysis.task_id == task_id).first()
        if not db_doc:
            raise HTTPException(status_code=404, detail="Task not found")
        
        return {
            "task_id": db_doc.task_id,
            "filename": db_doc.filename,
            "status": db_doc.status,
            "result": db_doc.result,
            "created_at": db_doc.created_at,
            "completed_at": db_doc.completed_at
        }
    finally:
        db.close()
    


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)