from fastapi import APIRouter, UploadFile, File, HTTPException
import shutil
import uuid
import os

from services.pdf_service import extract_text_with_pages
from services.chunk_service import split_pages_into_chunks
from services.embedding_service import generate_embeddings
from services.vector_store import store_chunks

router = APIRouter(
    prefix="/upload",
    tags=["Upload"]
)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/")
async def upload_pdf(file: UploadFile = File(...)):

    # Allow only PDF files
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    # Check if uploaded file is empty
    contents = await file.read()

    if len(contents) == 0:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty."
        )

    # Reset file pointer
    await file.seek(0)

    # Generate unique document ID
    document_id = str(uuid.uuid4())

    file_path = os.path.join(
        UPLOAD_FOLDER,
        f"{document_id}.pdf"
    )

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text page by page
    pages = extract_text_with_pages(file_path)

    # Split pages into chunks
    chunks = split_pages_into_chunks(pages)

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Store in ChromaDB
    store_chunks(
        document_id=document_id,
        chunks=chunks,
        embeddings=embeddings
    )

    return {
        "message": "PDF uploaded successfully.",
        "document_id": document_id,
        "filename": file.filename,
        "chunks": len(chunks)
    }