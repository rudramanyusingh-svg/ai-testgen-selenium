import os

# Placeholder for future API keys if you wire in OpenAI or another LLM
# Cursor is IDE-based, so you don't call it from here directly.
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

if not OPENAI_API_KEY:
    print("INFO: OPENAI_API_KEY not set. Running in template-only mode (no external AI).")
