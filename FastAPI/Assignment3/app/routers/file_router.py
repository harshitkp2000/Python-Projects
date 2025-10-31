from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from fastapi.responses import StreamingResponse
from app.services import file_service
from io import BytesIO

router = APIRouter()


@router.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")
    result = await file_service.process_csv(file)
    return {"message": result}


@router.post("/add")
async def add_record(data: dict):
    record = await file_service.add_manual_record(data)
    return record


@router.get("/download")
async def download_data(format: str = Query("csv", enum=["csv", "xls", "xlsx"])):
    buffer, media_type, filename = await file_service.download_records(format)
    return StreamingResponse(buffer, media_type=media_type, headers={
        "Content-Disposition": f"attachment; filename={filename}"
    })
