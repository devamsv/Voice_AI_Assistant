import os
import tempfile

import sounddevice as sd
import soundfile as sf
from openai import OpenAI

from config import LANGUAGE, OPENAI_API_KEY, AUDIO_DIR


class SpeechRecognizer:
    """Handle speech-to-text conversion using the microphone."""

    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)
        # Use default input device
        self.sample_rate = 16_000
        os.makedirs(AUDIO_DIR, exist_ok=True)
        print("Microphone ready (sounddevice backend, no PyAudio needed).")

    def listen(self, timeout=5, phrase_time_limit=10):
        """Listen for speech and convert to text."""
        try:
            duration = phrase_time_limit
            print(f"Listening for up to {duration} seconds...")

            recording = sd.rec(
                int(duration * self.sample_rate),
                samplerate=self.sample_rate,
                channels=1,
                dtype="float32",
            )
            sd.wait()  # Block until recording is finished

            # Save to a temporary WAV file
            with tempfile.NamedTemporaryFile(
                suffix=".wav", delete=False, dir=AUDIO_DIR
            ) as tmp:
                filepath = tmp.name
                sf.write(filepath, recording, self.sample_rate)

            print("Transcribing audio with OpenAI...")
            with open(filepath, "rb") as audio_file:
                transcription = self.client.audio.transcriptions.create(
                    model="whisper-1",
                    file=audio_file,
                    language=LANGUAGE.split("-")[0],  # e.g. "en" from "en-US"
                )

            text = transcription.text.strip()
            if not text:
                return None
            return text
        except Exception as e:
            print(f"Error during recording/transcription: {e}")
            return None

    def listen_continuous(self, callback):
        """Continuously listen and call callback with recognized text."""
        while True:
            text = self.listen()
            if text:
                callback(text)

