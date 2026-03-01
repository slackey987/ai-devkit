import anthropic
from .config import ANTHROPIC_API_KEY

DEFAULT_MODEL = "claude-sonnet-4-6"

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)


def get_completion(prompt: str, system_prompt: str = "", model: str = DEFAULT_MODEL) -> str:
    message = client.messages.create(
        model=model,
        max_tokens=2000,
        temperature=0.0,
        system=system_prompt,
        messages=[{"role": "user", "content": prompt}],
    )
    return message.content[0].text
