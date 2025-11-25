import os
import pytest
from dotenv import load_dotenv
from app.conversation.conversation import GptConversation, AzureGptConversation
from app.conversation.datatypes import AuthTypeEnum, ModelConfig

load_dotenv()

def test_azure_gpt_conversation():
    model_config = ModelConfig(
        model="gpt-4o",
        temperature=0.2,
        presence_penalty=0,
        frequency_penalty=0,
        top_p=1,
        chatter_type=AuthTypeEnum.ServerAzureOpenAI,
        openai_api_key=None,
    )

    chatter = AzureGptConversation(model_config)
    chatter.set_api_key(None, "test")

    res, usage = chatter.chat(
        messages=[
            ("system", "You are a helpful assistant."),
            ("user", "What is the capital of France?"),
        ]
    )
    assert res is not None
    assert usage is not None


def test_gpt_conversation():
    model_config = ModelConfig(
        model="gpt-4o",
        temperature=0.2,
        presence_penalty=0,
        frequency_penalty=0,
        top_p=1,
        chatter_type=AuthTypeEnum.ClientOpenAI,
        openai_api_key=os.getenv("OPENAI_API_KEY"),
    )
    chatter = GptConversation(model_config)
    chatter.set_api_key(None, "test")

    res, usage = chatter.chat(
        messages=[
            ("system", "You are a helpful assistant."),
            ("user", "What is the capital of France?"),
        ]
    )
    assert res is not None
    assert usage is not None