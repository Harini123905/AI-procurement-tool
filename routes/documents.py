from fastapi import APIRouter, UploadFile, File
from agents.document_agent import DocumentAgent
from rag.vector_store import reset_store  # ← import here
import os
import shutil

router = APIRouter()
agent = DocumentAgent()

@router.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    
    reset_store()  # ← called here before every upload
    
    # Save file
    upload_folder = "uploaded_files"
    os.makedirs(upload_folder, exist_ok=True)
    file_path = f"{upload_folder}/{file.filename}"
    
    with open(file_path, "wb") as f:
        shutil.copyfileobj(file.file, f)
    
    # Process document
    result = agent.process(file_path)
    return result