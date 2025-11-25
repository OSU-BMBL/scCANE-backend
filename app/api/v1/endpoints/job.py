import os
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import FileResponse
from typing import Optional
from app.core.config import settings

router = APIRouter()

@router.post("/file/{job_id}")
async def upload_file(job_id: str, file: UploadFile = File(...)):
    """
    Upload a file for a specific job ID
    
    Args:
        job_id: The job identifier
        file: The file to upload
    
    Returns:
        Information about the uploaded file
    """
    try:
        # Create job-specific directory
        UPLOAD_DIR = settings.DATA_FOLDER
        JOB_DIR = Path(UPLOAD_DIR) / "jobs"
        JOB_DIR.mkdir(exist_ok=True)
        JOB_ID_DIR = JOB_DIR / job_id
        JOB_ID_DIR.mkdir(exist_ok=True)
        
        # Save the file
        file_path = JOB_ID_DIR / file.filename
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
        
        # Get file size
        file_size = os.path.getsize(file_path)
        
        return {
            "message": "File uploaded successfully",
            "job_id": job_id,
            "filename": file.filename,
            "content_type": file.content_type,
            "file_size": file_size,
            "file_path": str(file_path)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error uploading file: {str(e)}")


@router.get("/files/{job_id}")
async def list_job_files(job_id: str):
    """
    List all files for a specific job ID
    
    Args:
        job_id: The job identifier
    
    Returns:
        List of files for the job
    """
    try:
        # Use the same path structure as upload_file()
        UPLOAD_DIR = settings.DATA_FOLDER
        JOB_DIR = Path(UPLOAD_DIR) / "jobs"
        JOB_ID_DIR = JOB_DIR / job_id
        
        if not JOB_ID_DIR.exists():
            return {
                "job_id": job_id,
                "files": []
            }
        
        files = []
        for file_path in JOB_ID_DIR.iterdir():
            if file_path.is_file():
                files.append({
                    "filename": file_path.name,
                    "filesize": file_path.stat().st_size,
                    "path": str(file_path)
                })
        
        return {
            "job_id": job_id,
            "files": files
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing files: {str(e)}")


@router.get("/file/{job_id}/{file_name}")
async def download_file(job_id: str, file_name: str):
    """
    Download a specific file for a job ID
    
    Args:
        job_id: The job identifier
        file_name: The name of the file to download
    
    Returns:
        The file as a download
    """
    try:
        # Use the same path structure as upload_file()
        UPLOAD_DIR = settings.DATA_FOLDER
        JOB_DIR = Path(UPLOAD_DIR) / "jobs"
        JOB_ID_DIR = JOB_DIR / job_id
        file_path = JOB_ID_DIR / file_name
        
        # Check if file exists
        if not file_path.exists():
            raise HTTPException(status_code=404, detail=f"File '{file_name}' not found for job '{job_id}'")
        
        # Check if it's actually a file (not a directory)
        if not file_path.is_file():
            raise HTTPException(status_code=400, detail=f"'{file_name}' is not a file")
        
        # Return the file
        return FileResponse(
            path=str(file_path),
            filename=file_name,
            media_type='application/octet-stream'
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error downloading file: {str(e)}")

