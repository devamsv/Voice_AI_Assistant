from speech_to_text import SpeechRecognizer
from text_to_speech import TextToSpeech
from assistant import VoiceAssistant

def main():
    """Main function."""
    print("=" * 60)
    print("🎤 Real-Time Voice AI Assistant")
    print("=" * 60)
    
    # Initialize components
    print("\nInitializing components...")
    recognizer = SpeechRecognizer()
    tts = TextToSpeech(use_openai_tts=True)
    assistant = VoiceAssistant()
    print("✓ All components ready")
    
    print("\n" + "=" * 60)
    print("Say 'quit' or 'exit' to stop")
    print("=" * 60)
    
    while True:
        # Listen for speech
        text = recognizer.listen()
        
        if not text:
            continue
        
        print(f"\n👤 You said: {text}")
        
        # Check for exit command
        if text.lower() in ['quit', 'exit', 'stop']:
            tts.speak("Goodbye!")
            print("Goodbye! 👋")
            break
        
        # Process query
        print("🤖 Thinking...")
        response = assistant.process_query(text)
        print(f"🤖 Response: {response}")
        
        # Speak response
        print("🔊 Speaking...")
        tts.speak(response)

if __name__ == "__main__":
    main()