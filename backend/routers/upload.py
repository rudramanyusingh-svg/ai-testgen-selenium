from fastapi import APIRouter, UploadFile, File
import shutil
import uuid
import os

router = APIRouter(prefix="/upload", tags=["Upload"])

UPLOAD_DIR = "backend/data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("")
async def upload_file(file: UploadFile = File(...)):
    file_id = str(uuid.uuid4())
    ext = file.filename.split(".")[-1].lower()
    dest = os.path.join(UPLOAD_DIR, f"{file_id}.{ext}")

    with open(dest, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return {
        "file_id": file_id,
        "path": dest,
        "original_name": file.filename,
    }
