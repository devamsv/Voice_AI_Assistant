import base64
import streamlit as st

from assistant import VoiceAssistant
from speech_to_text import SpeechRecognizer
from text_to_speech import TextToSpeech


def get_assistant():
    if "voice_assistant" not in st.session_state:
        st.session_state.voice_assistant = VoiceAssistant()
    return st.session_state.voice_assistant


def get_voice_components():
    if "speech_recognizer" not in st.session_state:
        st.session_state.speech_recognizer = SpeechRecognizer()
    if "tts" not in st.session_state:
        # Use OpenAI TTS for Streamlit (we'll handle playback in the browser)
        st.session_state.tts = TextToSpeech(use_openai_tts=True)
    return st.session_state.speech_recognizer, st.session_state.tts


def play_audio_autoplay(path: str):
    """Play audio in the browser with autoplay using a data URI."""
    try:
        with open(path, "rb") as f:
            audio_bytes = f.read()
    except FileNotFoundError:
        st.warning("Audio file could not be played.")
        return

    b64 = base64.b64encode(audio_bytes).decode("utf-8")
    audio_html = f"""
        <audio autoplay="true">
            <source src="data:audio/mp3;base64,{b64}" type="audio/mpeg">
        </audio>
    """
    st.markdown(audio_html, unsafe_allow_html=True)


def main():
    st.set_page_config(page_title="Voice AI Assistant", page_icon="🎤")

    st.title("🎤 Voice AI Assistant")
    st.write("Type a message or use the **Voice input** button below.")

    assistant = get_assistant()
    recognizer, tts = get_voice_components()

    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Show chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # --- Voice interaction section ---
    st.subheader("Voice mode")
    st.caption("Uses your computer's microphone and speakers (runs locally on this machine).")

    if st.button("🎙️ Speak now"):
        with st.spinner("Listening..."):
            spoken_text = recognizer.listen()

        if spoken_text:
            # Show and store user message
            st.session_state.messages.append({"role": "user", "content": spoken_text})
            with st.chat_message("user"):
                st.markdown(spoken_text)

            # Get assistant response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = assistant.process_query(spoken_text)
                st.markdown(response)

            st.session_state.messages.append({"role": "assistant", "content": response})

            # Generate audio via OpenAI TTS and autoplay it in the browser
            audio_path = tts.generate_audio_file(response, filename="ui_response.mp3")
            play_audio_autoplay(audio_path)
        else:
            st.warning("Didn't catch anything from the microphone. Please try again.")

    st.divider()

    # --- Text chat input ---
    prompt = st.chat_input("Say something...")

    if prompt:
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = assistant.process_query(prompt)
            st.markdown(response)

        st.session_state.messages.append({"role": "assistant", "content": response})

        # Also speak the response for text questions
        audio_path = tts.generate_audio_file(response, filename="ui_response_text.mp3")
        play_audio_autoplay(audio_path)


if __name__ == "__main__":
    main()

