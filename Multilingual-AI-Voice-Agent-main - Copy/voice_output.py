# # from gtts import gTTS
# # import playsound
# import os
# from gtts import gTTS
# from pydub import AudioSegment
# from pydub.playback import play

# def speak_hindi(text):
#     tts = gTTS(text=text, lang='hi')
#     tts.save("output.mp3")
#     # playsound.playsound("output.mp3")
#     sound = AudioSegment.from_mp3("output.mp3")
#     play(sound)
#     os.remove("output.mp3")  # Optional: delete file after speaking

# # Test the function
# speak_hindi("नमस्ते! मैं आपकी सहायता के लिए तैयार हूँ।")



# original version
import os
from gtts import gTTS
from pydub import AudioSegment
from pydub.playback import play


def speak_english(text):
    """
    Convert English text to speech and play it.
    """
    try:
        tts = gTTS(text=text, lang='en')
        tts.save("output_en.mp3")
        sound = AudioSegment.from_mp3("output_en.mp3")
        play(sound)
    finally:
        if os.path.exists("output_en.mp3"):
            os.remove("output_en.mp3")  # clean up after playback


def speak_hindi(text):
    """
    Convert Hindi text to speech and play it.
    """
    try:
        tts = gTTS(text=text, lang='hi')
        tts.save("output_hi.mp3")
        sound = AudioSegment.from_mp3("output_hi.mp3")
        play(sound)
    finally:
        if os.path.exists("output_hi.mp3"):
            os.remove("output_hi.mp3")  # clean up after playback


# 🔹 Quick test when running directly
if __name__ == "__main__":
    print("Testing English voice output...")
    speak_english("Hello! I am ready to assist you.")

    print("Testing Hindi voice output...")
    speak_hindi("नमस्ते! मैं आपकी सहायता के लिए तैयार हूँ।")


