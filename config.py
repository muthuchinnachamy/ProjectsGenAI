import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Get API key as STRING
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Models
EMBED_MODEL = "text-embedding-3-small"
LLM_MODEL = "gpt-4o-mini"

# Chunking
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
