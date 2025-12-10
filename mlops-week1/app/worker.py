import time
from celery import Celery
from app import config

# Configure Celery to use Redis
celery_app = Celery(
    "worker",
    broker=config.CELERY_BROKER_URL,
    backend=config.CELERY_RESULT_BACKEND
)

@celery_app.task(name="process_data_task")
def process_data_task(filename: str, row_count: int):
    """
    This runs inside the 'worker' container, NOT the 'web' container.
    """
    print(f"WORKER: Received file {filename} with {row_count} rows.")
    
    # Simulate heavy lifting (Matrix multiplication, ETL, etc.)
    print("WORKER: Starting heavy processing...")
    time.sleep(config.TASK_PROCESSING_TIME) # Simulating a long task
    
    result = f"Processed {row_count} rows from {filename} successfully."
    print(f"WORKER: {result}")
    return result