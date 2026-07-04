import speech_recognition as sr

class SpeechTranscriber:
    def __init__(self):
        # Initialize the recognizer
        self.recognizer = sr.Recognizer()
        
    def listen_and_transcribe(self):
        """
        Listens to microphone input and converts it to text.
        Returns the transcribed text or an error message.
        """
        # Use the default microphone as the audio source
        with sr.Microphone() as source:
            print("\n[System] Adjusting for ambient noise... please wait.")
            # This helps the recognizer filter out background noise
            self.recognizer.adjust_for_ambient_noise(source, duration=1.0)
            
            print("[System] Microphone is live. Speak now...")
            
            try:
                # Listen for the user's input
                # timeout: How long to wait for speech before giving up
                # phrase_time_limit: Maximum length of a single phrase
                audio_data = self.recognizer.listen(source, timeout=5, phrase_time_limit=15)
                
                print("[System] Processing audio...")
                
                # Using Google's free Web Speech API
                # Note: You can change 'en-US' to other language codes if needed!
                text = self.recognizer.recognize_google(audio_data, language='en-US')
                return text
                
            except sr.UnknownValueError:
                return "[Error] Sorry, I couldn't understand the audio. Please try again."
            except sr.RequestError as e:
                return f"[Error] API unavailable. Check your internet connection. Details: {e}"
            except sr.WaitTimeoutError:
                return "[System] No speech detected. Listening timed out."
            except Exception as e:
                return f"[Error] An unexpected error occurred: {e}"

# --- Example Usage ---
if __name__ == "__main__":
    transcriber = SpeechTranscriber()
    
    while True:
        input("\nPress 'Enter' to start listening (or 'Ctrl+C' to quit)...")
        result = transcriber.listen_and_transcribe()
        print(f"\n>> Transcribed Text: {result}")