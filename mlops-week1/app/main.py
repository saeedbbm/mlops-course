from fastapi import FastAPI
from pydantic import BaseModel
from app.worker import process_data_task # Import the task definition

app = FastAPI()

# Input Validation
class JobRequest(BaseModel):
    filename: str
    row_count: int

@app.post("/submit_job")
async def submit_job(job: JobRequest):
    # CRITICAL: We do NOT do the work here. 
    # We send a message to the queue.
    task = process_data_task.delay(job.filename, job.row_count)
    
    return {
        "message": "Job received. The receptionist has passed it to the worker.",
        "task_id": task.id,
        "status": "Processing in background"
    }