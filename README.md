## Voice AI Assistant

Simple voice-enabled AI assistant with two entry points:

- **CLI mode**: run `python main.py` for a terminal-based voice assistant.
- **Web UI mode**: run `streamlit run streamlit_app.py` for a chat-style web interface with voice input/output.

### Features

- Speech-to-text via OpenAI Whisper (`speech_to_text.py`).
- Text responses via OpenAI Chat Completions (`assistant.py`).
- Text-to-speech via OpenAI TTS and optional local TTS (`text_to_speech.py`).
- Streamlit UI with both text and voice modes (`streamlit_app.py`).

### Setup

1. Create and activate a virtual environment (recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in this folder:

```bash
OPENAI_API_KEY=your_api_key_here
```

### Running

- **CLI voice assistant**:

```bash
python main.py
```

- **Streamlit web UI**:

```bash
streamlit run streamlit_app.py
```

