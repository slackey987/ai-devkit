# ai-devkit

Reusable kickstarter library for AI projects. Pre-configures Anthropic, OpenAI, and GitHub clients from environment variables.

## Setup

1. Clone this repo
2. Copy `.env.example` to `.env` and fill in your keys
3. Install as an editable package:
   ```bash
   pip install -e .
   ```

## Usage

```python
from ai_devkit import anthropic_client, openai_client, gh

# Anthropic
response = anthropic_client.get_completion("Hello!")

# OpenAI
response = openai_client.get_completion("Hello!")

# GitHub
repo = gh.get_repo("username/repo")
```

## Environment Variables

| Variable | Description |
|---|---|
| `ANTHROPIC_API_KEY` | Anthropic API key from console.anthropic.com |
| `OPENAI_API_KEY` | OpenAI API key from platform.openai.com |
| `GITHUB_TOKEN` | GitHub personal access token |
