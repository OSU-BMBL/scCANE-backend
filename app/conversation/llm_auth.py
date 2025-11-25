import os
from typing import Optional
from .datatypes import AuthTypeEnum
from .constants import OPENAI_MODEL

def llm_get_model_by_AuthType(auth_type: AuthTypeEnum | None, model: Optional[str]):
    default_model = model if model is not None and len(model) > 0 else "gpt-3.5-turbo"
    if auth_type is None or auth_type == AuthTypeEnum.ClientOpenAI:
        return default_model
    
    model = os.environ.get(OPENAI_MODEL, default_model)
    return model if len(model) > 0 else default_model


