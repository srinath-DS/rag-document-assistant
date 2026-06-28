from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from services.rag_service import answer_question
from services.chat_service import save_chat, get_chat_history

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


class ChatRequest(BaseModel):
    document_id: str
    question: str


@router.post("/")
def chat(request: ChatRequest):

    # Validate empty question
    if not request.question.strip():
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    response = answer_question(
        request.document_id,
        request.question
    )

    save_chat(
        request.document_id,
        request.question,
        response["answer"]
    )

    return response


@router.get("/history/{document_id}")
def history(document_id: str):

    return {
        "document_id": document_id,
        "history": get_chat_history(document_id)
    }