import pyttsx3
from openai import OpenAI
from config import OPENAI_API_KEY
import os
from config import AUDIO_DIR

class TextToSpeech:
    """Handle text-to-speech conversion."""
    
    def __init__(self, use_openai_tts=True):
        self.use_openai_tts = use_openai_tts
        
        if use_openai_tts:
            self.client = OpenAI(api_key=OPENAI_API_KEY)
        else:
            # Use local TTS
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 150)
            self.engine.setProperty('volume', 0.9)
    
    def speak(self, text):
        """Convert text to speech and play."""
        if self.use_openai_tts:
            self._speak_openai(text)
        else:
            self._speak_local(text)
    
    def generate_audio_file(self, text, filename: str = "response.mp3"):
        """Generate an audio file from text and return its path (no playback)."""
        os.makedirs(AUDIO_DIR, exist_ok=True)
        filepath = os.path.join(AUDIO_DIR, filename)
        
        response = self.client.audio.speech.create(
            model="tts-1",
            voice="alloy",
            input=text
        )
        
        response.stream_to_file(filepath)
        return filepath
    
    def _speak_openai(self, text):
        """Use OpenAI TTS and play via system audio player."""
        filepath = self.generate_audio_file(text)
        
        # Play audio (platform dependent)
        import platform
        system = platform.system()
        if system == "Darwin":  # macOS
            os.system(f"afplay {filepath}")
        elif system == "Linux":
            os.system(f"mpg123 {filepath}")
        elif system == "Windows":
            os.system(f"start {filepath}")
    
    def _speak_local(self, text):
        """Use local TTS.

        In interactive environments (like Streamlit), re-initialize the engine
        on each call to avoid 'run loop already started' errors.
        """
        engine = pyttsx3.init()
        engine.setProperty('rate', 150)
        engine.setProperty('volume', 0.9)
        engine.say(text)
        engine.runAndWait()