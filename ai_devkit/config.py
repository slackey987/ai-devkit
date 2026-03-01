import os
import warnings
from dotenv import load_dotenv

load_dotenv()

ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
GITHUB_TOKEN = os.environ.get("GITHUB_TOKEN")

if not ANTHROPIC_API_KEY:
    warnings.warn("ANTHROPIC_API_KEY not set. Anthropic client will not work.")
if not OPENAI_API_KEY:
    warnings.warn("OPENAI_API_KEY not set. OpenAI client will not work.")
if not GITHUB_TOKEN:
    warnings.warn("GITHUB_TOKEN not set. GitHub client will not work.")
