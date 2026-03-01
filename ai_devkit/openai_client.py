import openai
from .config import OPENAI_API_KEY

DEFAULT_MODEL = "gpt-4o"

client = openai.OpenAI(api_key=OPENAI_API_KEY)


def get_completion(prompt: str, system_prompt: str = "", model: str = DEFAULT_MODEL) -> str:
    messages = []
    if system_prompt:
        messages.append({"role": "system", "content": system_prompt})
    messages.append({"role": "user", "content": prompt})

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=0.0,
    )
    return response.choices[0].message.content
