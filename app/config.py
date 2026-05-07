import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
HF_TOKEN = os.getenv("HF_TOKEN")

if HF_TOKEN:
	os.environ.setdefault("HUGGINGFACE_HUB_TOKEN", HF_TOKEN)
