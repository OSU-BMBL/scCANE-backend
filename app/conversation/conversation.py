import os
import logging
from abc import ABC, abstractmethod
from typing import List, Tuple
from langchain_core.messages import (
    BaseMessage, 
    SystemMessage, 
    HumanMessage, 
    AIMessage,
)
from langchain_core.outputs import LLMResult
from langchain_openai import ChatOpenAI, AzureChatOpenAI
from langchain_community.callbacks.openai_info import OpenAICallbackHandler


from app.conversation.constants import (
    AZURE_OPENAI_ENDPOINT, 
    OPENAI_API_KEY, 
    OPENAI_API_VERSION,
    OPENAI_DEPLOYMENT_NAME, 
    OPENAI_MODEL, 
    OPENAI_MAX_OUTPUT_TOKENS
)
from app.conversation.datatypes import AuthTypeEnum, ModelConfig
from app.core.config import settings

logger = logging.getLogger(__name__)


class Conversation:
    def __init__(self, model_config: ModelConfig):
        self.model_config = model_config
        self.llm = None
        self.user: str | None = None
    
    @abstractmethod
    def chat(self, messages: List[Tuple[str, str]]):
        pass

    def set_api_key(self, api_key: str | None = None, user_name: str | None = None):
        self.user = user_name

class GptConversation(Conversation):
    def __init__(self, model_config: ModelConfig):
        super().__init__(model_config)
        self.messages = []

    def _add_messages(self, messages: List[Tuple[str, str] | BaseMessage]):
        for message in messages:
            if message[0].lower() == "system":
                self.messages.append(SystemMessage(content=message[1]))
            elif message[0].lower() == "user" or message[0].lower() == "human":
                self.messages.append(HumanMessage(content=message[1]))
            elif message[0].lower() == "assistant" or message[0].lower() == "ai":
                self.messages.append(AIMessage(content=message[1]))
            else:
                self.messages.append(HumanMessage(content=message[1]))


    def _normalize_token_usage(self, result: LLMResult, callback_handler: OpenAICallbackHandler):
        token_usage = {}
        try:
            if hasattr(result, "llm_output") and result.llm_output is not None:
                raw = result.llm_output.get("token_usage") or result.llm_output.get("usage")
                if isinstance(raw, dict):
                    token_usage = {
                        "total_tokens": raw.get("total_tokens") or raw.get("total"),
                        "prompt_tokens": raw.get("prompt_tokens") or raw.get("prompt"),
                        "completion_tokens": raw.get("completion_tokens") or raw.get("completion"),
                    }
        except Exception:
            pass
        if not token_usage:
            token_usage = {
                "total_tokens": getattr(callback_handler, "total_tokens", 0),
                "prompt_tokens": getattr(callback_handler, "prompt_tokens", 0),
                "completion_tokens": getattr(callback_handler, "completion_tokens", 0),
            }
        return token_usage

    def chat(self, messages: List[Tuple[str, str]]):
        if self.llm is None:
            raise ValueError("LLM is not initialized")

        self._add_messages(messages)

        callback_handler = OpenAICallbackHandler()
        result = self.llm.generate(
            messages=[self.messages],
            callbacks=[callback_handler],
        )
        response = result.generations[0][0].text
        # Try to normalize token usage across providers
        token_usage = self._normalize_token_usage(result, callback_handler)
        return response, token_usage

    def set_api_key(self, api_key: str, user_name: str):
        super().set_api_key(api_key, user_name)
        api_key = self.model_config.openai_api_key
        model = self.model_config.model
        if self.model_config.chatter_type == AuthTypeEnum.ServerOpenAI:
            model = {
                "model": settings.OPENAI_MODEL,
                "api_key": settings.OPENAI_API_KEY,
                "temperature": self.model_config.temperature,
                "presence_penalty": self.model_config.presence_penalty,
                "frequency_penalty": self.model_config.frequency_penalty,
                "top_p": self.model_config.top_p,
                "max_tokens": settings.OPENAI_MAX_OUTPUT_TOKENS,
            }

        self.llm = ChatOpenAI(
            model=model,
            temperature=self.model_config.temperature,
            presence_penalty=self.model_config.presence_penalty,
            frequency_penalty=self.model_config.frequency_penalty,
            top_p=self.model_config.top_p,
            api_key=api_key,
        )
        try:
            self.llm.generate(
                messages=[[HumanMessage(content="Hi, how are you?")]],
            )
        except Exception as e:
            logger.error(e)
            raise e

class AzureGptConversation(GptConversation):
    def __init__(self, model_config: ModelConfig):
        super().__init__(model_config)
        self.messages = []

    def set_api_key(self, api_key: str, user_name: str):
        self.user = user_name
        self.llm = AzureChatOpenAI(
            model_name=os.environ.get(OPENAI_MODEL, None),
            deployment_name=os.environ.get(OPENAI_DEPLOYMENT_NAME, None),
            temperature=float(self.model_config.temperature),
            presence_penalty=self.model_config.presence_penalty,
            frequency_penalty=self.model_config.frequency_penalty,
            top_p=self.model_config.top_p,
            azure_endpoint=os.environ.get(AZURE_OPENAI_ENDPOINT, None),
            api_key=os.environ.get(OPENAI_API_KEY, None),
            api_version=os.environ.get(OPENAI_API_VERSION, None),
            max_tokens=int(os.environ.get(OPENAI_MAX_OUTPUT_TOKENS, None)),
        )
        try:
            self.llm.generate(
                messages=[[HumanMessage(content="Hi, how are you?")]]
            )
        except Exception as e:
            logger.error(e)
            raise e


    def chat(self, messages: List[Tuple[str, str]]):
        if self.llm is None:
            raise ValueError("LLM is not initialized")

        self._add_messages(messages)
        callback_handler = OpenAICallbackHandler()
        try:
            result = self.llm.generate(
                messages=[self.messages],
                callbacks=[callback_handler],
            )
            response = result.generations[0][0].text
            token_usage = self._normalize_token_usage(result, callback_handler)
            return response, token_usage
        except Exception as e:
            logger.error(e)
            raise e