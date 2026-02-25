from fastapi import FastAPI, File, UploadFile, Form, HTTPException, BackgroundTasks
import os
import uuid
import asyncio

from crewai import Crew, Process
from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from task import verify_document, analyze_financials, assess_risk, provide_recommendations
from database import Database

app = FastAPI(title="Financial Document Analyzer")
db = Database()

def run_crew(query: str, file_path: str):
    """To run the whole crew with multiple tasks and agents"""
    financial_crew = Crew(
        agents=[verifier, financial_analyst, risk_assessor, investment_advisor],
        tasks=[verify_document, analyze_financials, assess_risk, provide_recommendations],
        process=Process.sequential,
        verbose=True,
        share_crew=False, # Disable sharing to avoid telemetry/analytics
    )
    
    # Passing the inputs correctly to be used by tasks
    result = financial_crew.kickoff(inputs={'query': query, 'file_path': file_path})
    return result

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "Financial Document Analyzer API is running"}

@app.post("/analyze")
async def analyze_financial_document_endpoint(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document for investment insights")
):
    """Analyze financial document and provide comprehensive investment recommendations"""
    
    file_id = str(uuid.uuid4())
    os.makedirs("data", exist_ok=True)
    file_path = f"data/financial_document_{file_id}.pdf"
    
    try:
        # Save uploaded file
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)
        
        # Validate query
        if not query.strip():
            query = "Analyze this financial document for investment insights"
            
        # Define the processing task
        def process_analysis(f_id, f_path, q, original_filename):
            try:
                response = run_crew(query=q, file_path=f_path)
                db.save_result(f_id, original_filename, q, str(response))
            except Exception as e:
                db.save_result(f_id, original_filename, q, f"Error: {str(e)}")
            finally:
                if os.path.exists(f_path):
                    os.remove(f_path)

        # Add to background tasks for async processing (Queue Worker Model concept)
        background_tasks.add_task(process_analysis, file_id, file_path, query.strip(), file.filename)
        
        return {
            "status": "processing",
            "message": "Analysis started in background",
            "task_id": file_id,
            "query": query,
            "file_processed": file.filename
        }
        
    except Exception as e:
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=f"Error initiating analysis: {str(e)}")

@app.get("/result/{task_id}")
async def get_analysis_result(task_id: str):
    """Retrieve analysis results from the database"""
    result = db.get_result(task_id)
    if not result:
        # Check if the file is still being processed or if the task_id is invalid
        # For simplicity, we assume if it's not in DB, it's either processing or invalid
        return {"status": "pending", "message": "Analysis is still in progress or task ID is invalid"}
    
    return {
        "status": "completed",
        "task_id": result[0],
        "filename": result[1],
        "query": result[2],
        "analysis": result[3],
        "timestamp": result[4]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)