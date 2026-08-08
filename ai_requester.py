from huggingface_hub import AsyncInferenceClient
import asyncio
from data.config import (PROMPT_RU, PROMPT_EN, 
                        MODEL, TIMEOUT, 
                        MAX_TOKENS, TEMPERATURE, 
                        CURRENT_LANG)
from common.transtale import lang_config
import os
from dotenv import load_dotenv

load_dotenv()

client = AsyncInferenceClient(
    token=os.getenv("HF_TOKEN", "hf_toomanystr"),
    model=MODEL,
    timeout=TIMEOUT
)

if CURRENT_LANG == "ru":
    prompt = PROMPT_RU
elif CURRENT_LANG == "en":
    prompt = PROMPT_EN

async def send_to_llm(result_data: str):
    messages = [
        prompt,
        {
            "role": "user", 
            "content": f"{lang_config('llm_mess')}:\n{result_data}"
        }
    ]

    try:
        response = await client.chat_completion(
            messages=messages,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE
        )

        answer = response.choices[0].message.content

        if answer:
            print(f"\n[{lang_config('llm_answer')}]:\n{answer.strip()}")
    except Exception as e:
        print(f"{lang_config('llm_error')}: {e}")
    finally:
        await asyncio.sleep(0.8)