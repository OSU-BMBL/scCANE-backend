from enum import Enum
from typing import Optional

from pydantic import BaseModel


class AuthTypeEnum(Enum):
    Unknown = "Unknown"
    ServerAzureOpenAI = "ServerAzureOpenAI"
    ServerOpenAI = "ServerOpenAI"
    ClientOpenAI = "ClientOpenAI"
    ClientWASM = "ClientWASM"

class ModelConfig(BaseModel):
    model: str
    temperature: float
    presence_penalty: int
    frequency_penalty: int
    top_p: Optional[int]=None
    chatter_type: Optional[AuthTypeEnum]=AuthTypeEnum.Unknown
    openai_api_key: Optional[str]=None