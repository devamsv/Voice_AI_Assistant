import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
AUDIO_DIR = "audio"
MODEL_NAME = "gpt-3.5-turbo"
TEMPERATURE = 0.7
LANGUAGE = "en-US"