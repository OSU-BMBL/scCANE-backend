from typing import Any, Dict, List, Optional
from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ChatCompletionRequest(BaseModel):
    job_id: str
    model: Optional[str] = None
    messages: List[Dict[str, Any]]
    max_tokens: Optional[int] = None
    temperature: Optional[float] = None
    top_p: Optional[float] = None
    frequency_penalty: Optional[float] = None
    presence_penalty: Optional[float] = None
    
@router.post("/completions")
async def chat_completion(request: ChatCompletionRequest):
    """
    Chat completion endpoint
    """
    
    return {"message": "Chat completion", "job_id": request.job_id, "messages": request.messages}

@router.get("/")
async def get_chat_completion():
    return {"message": "Chat job list"}