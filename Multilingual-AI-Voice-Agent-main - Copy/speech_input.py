# import sounddevice as sd
# import soundfile as sf
# import speech_recognition as sr
# import sys

# def record_audio(filename="temp.wav", duration=5, fs=44100):
#     """
#     Record audio for a fixed duration and save to file.
#     """
#     print(f"🎤 Recording for {duration} seconds...")
#     recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
#     sd.wait()  # wait until recording is finished
#     sf.write(filename, recording, fs)
#     print(f"✅ Recording saved to {filename}")
#     return filename

# def get_hindi_input(duration=5):
#     """
#     Record and transcribe Hindi audio using Google Speech Recognition.
#     Runs ONCE and then exits.
#     """
#     file = record_audio(duration=duration)
#     recognizer = sr.Recognizer()
    
#     with sr.AudioFile(file) as source:
#         audio_data = recognizer.record(source)

#     try:
#         text = recognizer.recognize_google(audio_data, language="hi-IN")
#         print("🗣️ You said (Hindi):", text)
#         return text
#     except sr.UnknownValueError:
#         print("❌ Could not understand audio")
#         return ""
#     except sr.RequestError as e:
#         print(f"⚠️ Could not request results: {e}")
#         return ""

# def main():
#     get_hindi_input(duration=5)  # run once
#     print("✅ Done. Exiting program.")
#     sys.exit(0)  # ensure script terminates completely

# if __name__ == "__main__":
#     main()

import sounddevice as sd
import soundfile as sf
import speech_recognition as sr
import sys

def record_audio(filename="temp.wav", duration=5, fs=44100):
    """
    Record audio for a fixed duration and save to file.
    """
    print(f"🎤 Recording for {duration} seconds...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()  # wait until recording is finished
    sf.write(filename, recording, fs)
    print(f"✅ Recording saved to {filename}")
    return filename


def get_speech_input(duration=5):
    """
    Record and transcribe audio using Google Speech Recognition.
    Default is English, but also works for Hindi (hi-IN).
    """
    file = record_audio(duration=duration)
    recognizer = sr.Recognizer()

    with sr.AudioFile(file) as source:
        audio_data = recognizer.record(source)

    try:
        # Use "hi-IN" to cover both Hindi and English (Hinglish supported)
        text = recognizer.recognize_google(audio_data, language="hi-IN")
        print("🗣️ You said:", text)
        return text
    except sr.UnknownValueError:
        print("❌ Could not understand audio")
        return ""
    except sr.RequestError as e:
        print(f"⚠️ Could not request results: {e}")
        return ""


def main():
    user_text = get_speech_input(duration=5)  # run once
    if user_text:
        print("✅ Transcription:", user_text)
    else:
        print("⚠️ No transcription received.")
    sys.exit(0)  # ensure script terminates completely


if __name__ == "__main__":
    main()
