import speech_recognition as sr

def get_voice_input():

    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:

            print("🎤 Speak your symptoms...")

            recognizer.adjust_for_ambient_noise(source, duration=1)

            audio = recognizer.listen(source, timeout=5)

            text = recognizer.recognize_google(audio, language="ta-IN")

            return text

    except sr.UnknownValueError:
        return "❌ Voice not recognized"

    except sr.RequestError:
        return "❌ Internet connection problem"

    except Exception as e:
        return f"Error: {str(e)}"


# Test run
if __name__ == "__main__":
    result = get_voice_input()
    print("Recognized:", result)