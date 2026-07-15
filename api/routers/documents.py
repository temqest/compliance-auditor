import os
import shutil
import uuid
from fastapi import APIRouter, UploadFile, File
from config.settings import settings
from workers.tasks import process_new_document
from workers.celery_app import celery_app
from celery.result import AsyncResult

router = APIRouter(prefix="/documents", tags=["documents"])

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    unique_id = str(uuid.uuid4())
    safe_filename = f"{unique_id}_{file.filename}"
    file_path = os.path.join(settings.upload_dir, safe_filename)
    
    # Save the file locally
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    # Dispatch Celery task (added document_id parameter)
    task = process_new_document.delay(
        file_path=file_path, 
        filename=file.filename,
        document_id=unique_id
    )
    
    return {
        "filename": file.filename,
        "document_id": unique_id,
        "task_id": task.id,
        "message": "Document uploaded successfully and queued for processing."
    }

@router.get("/status/{task_id}")
async def get_task_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)
    return {
        "task_id": task_id,
        "status": task_result.status,
        "result": task_result.result if task_result.ready() else None
    }
