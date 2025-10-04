# import os
# import datetime
# import shutil
# from speech_input import get_hindi_input
# from voice_output import speak_hindi
# from langdetect import detect
# from emotion_module import detect_emotion
# from lead_followup_module import handle_lead_conversation
# from emergency_module import check_emergency


# def multi_lang_bot():
#     # 📞 Ask caller ID once in the console (no GUI pop-up)
#     caller_id = input("📞 Please enter your unique caller ID: ").strip()
#     if not caller_id:
#         print("⚠️ Caller ID is required. Exiting.")
#         return

#     # Create base recordings folder
#     base_dir = "recordings"
#     os.makedirs(base_dir, exist_ok=True)

#     # Create subfolder for this caller
#     caller_folder = os.path.join(base_dir, caller_id)
#     os.makedirs(caller_folder, exist_ok=True)

#     print(f"🎙️ Call started for caller ID: {caller_id}")
#     print(f"🎙️ All recordings for this caller will be saved in: {caller_folder}")

#     # Run call loop until user says stop word
#     while True:
#         user_input = get_hindi_input(duration=7)  # fixed 7-second recording
#         if not user_input:
#             speak_hindi("कोई इनपुट नहीं मिला।")
#             continue

#         # Save the raw input audio
#         if os.path.exists("temp.wav"):
#             timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
#             filename = f"call_{timestamp}.wav"
#             filepath = os.path.join(caller_folder, filename)
#             shutil.move("temp.wav", filepath)
#             print(f"✅ Saved recording: {filepath}")

#         # 🔴 Emergency check
#         if check_emergency(user_input):
#             speak_hindi("आपातकालीन स्थिति पाई गई है। कृपया शांत रहें। हम मदद के लिए कार्रवाई कर रहे हैं।")
#             continue

#         try:
#             detected_lang = detect(user_input)
#         except:
#             speak_hindi("भाषा पहचानने में समस्या हुई।")
#             continue

#         # 🧠 Detect emotion
#         emotion = detect_emotion(user_input)

#         # ----------------------------
#         # Hindi logic
#         # ----------------------------
#         if detected_lang == 'hi':
#             if "समय" in user_input:
#                 response = "अभी समय है तीन बजकर तीस मिनट"
#             elif "कैसे हो" in user_input:
#                 if emotion == "happy":
#                     response = "आप खुश हैं, यह सुनकर अच्छा लगा!"
#                 elif emotion == "sad":
#                     response = "अगर आप दुखी हैं, तो मैं सुन रहा हूँ। क्या मैं कुछ मदद कर सकता हूँ?"
#                 else:
#                     response = "मैं ठीक हूँ, धन्यवाद!"
#             elif "बंद" in user_input:
#                 response = "धन्यवाद!"
#                 speak_hindi(response)
#                 break
#             else:
#                 response = handle_lead_conversation(user_input)

#             speak_hindi(response)

#         # ----------------------------
#         # English logic
#         # ----------------------------
#         elif detected_lang == 'en':
#             if "time" in user_input.lower():
#                 response = "The current time is 3:30 PM."
#             elif "how are you" in user_input.lower():
#                 if emotion == "happy":
#                     response = "You sound happy — that's awesome!"
#                 elif emotion == "sad":
#                     response = "I'm here for you if you're feeling down."
#                 else:
#                     response = "I'm doing great, thank you!"
#             elif "bye" in user_input.lower():
#                 response = "Goodbye!"
#                 speak_hindi(response)
#                 break
#             else:
#                 response = handle_lead_conversation(user_input)

#             speak_hindi(response)

#         # ----------------------------
#         # Unrecognized language
#         # ----------------------------
#         else:
#             speak_hindi("यह भाषा समर्थित नहीं है।")


# # 🔁 Run the bot
# if __name__ == "__main__":
#     multi_lang_bot()

import os
import datetime
import shutil
from speech_input import get_speech_input
from voice_output import speak_hindi, speak_english
from langdetect import detect
from emotion_module import detect_emotion
from lead_followup_module import handle_lead_conversation
from emergency_module import check_emergency


def multi_lang_bot():
    # 📞 Ask caller ID once
    caller_id = input("📞 Enter your unique caller ID: ").strip()
    if not caller_id:
        caller_id = datetime.datetime.now().strftime("caller_%Y%m%d_%H%M%S")

    # Create recordings folder
    base_dir = "recordings"
    os.makedirs(base_dir, exist_ok=True)
    caller_folder = os.path.join(base_dir, caller_id)
    os.makedirs(caller_folder, exist_ok=True)

    print(f"🎙️ Call started for caller {caller_id}")
    print(f"🎙️ Recordings will be stored in {caller_folder}")

    # 🔁 Call loop until exit
    while True:
        user_input = get_speech_input(duration=7)  # record once
        if not user_input:
            continue

        # Save the raw audio
        if os.path.exists("temp.wav"):
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filepath = os.path.join(caller_folder, f"call_{timestamp}.wav")
            shutil.move("temp.wav", filepath)
            print(f"✅ Saved recording: {filepath}")

        # Emergency check first
        if check_emergency(user_input):
            speak_english("Emergency detected. Stay calm, we are taking action.")
            continue

        # Detect language
        try:
            detected_lang = detect(user_input)
        except:
            speak_english("Sorry, I could not detect the language.")
            continue

        # Detect emotion
        emotion = detect_emotion(user_input)

        # ---------------- English branch ----------------
        if detected_lang == "en":
            if "bye" in user_input.lower():
                speak_english("Goodbye!")
                break
            elif "how are you" in user_input.lower():
                if emotion == "happy":
                    speak_english("You sound happy, that’s awesome!")
                elif emotion == "sad":
                    speak_english("I hear you. I’m here if you’re feeling down.")
                else:
                    speak_english("I’m doing great, thank you!")
            elif "time" in user_input.lower():
                speak_english("The current time is 3:30 PM.")
            else:
                speak_english(handle_lead_conversation(user_input))

        # ---------------- Hindi branch ----------------
        elif detected_lang == "hi":
            if "बंद" in user_input:
                speak_hindi("धन्यवाद!")
                break
            elif "कैसे हो" in user_input:
                if emotion == "happy":
                    speak_hindi("आप खुश हैं, यह सुनकर अच्छा लगा!")
                elif emotion == "sad":
                    speak_hindi("अगर आप दुखी हैं, तो मैं सुन रहा हूँ। क्या मैं मदद कर सकता हूँ?")
                else:
                    speak_hindi("मैं ठीक हूँ, धन्यवाद!")
            elif "समय" in user_input:
                speak_hindi("अभी समय है तीन बजकर तीस मिनट")
            else:
                speak_hindi(handle_lead_conversation(user_input))

        # ---------------- Other/Unsupported ----------------
        else:
            speak_english("I can only handle English and Hindi for now.")


if __name__ == "__main__":
    multi_lang_bot()

# def multi_lang_bot_qna():
#     # Predefined questions and answers
#     qa_dict = {
#         "Hello?": "Hello! Welcome to VERSA VOICE E-commerce Customer Support. How may I assist you today?",
#         " मेरा ऑर्डर अभी तक डिलीवर क्यों नहीं हुआ?": "कृपया मुझे आपका ऑर्डर नंबर दें, मैं स्टेटस चेक करता हूँ।",
#         "मेरा ऑर्डर नंबर 12345 है।": " धन्यवाद। आपके ऑर्डर की डिलीवरी कल तक हो जाएगी।",
#         "क्या मुझे कोई ट्रैकिंग लिंक मिलेगा?": "हाँ, ट्रैकिंग लिंक आपको आपके ईमेल पर भेज दिया जाएगा।"
#         "धन्यवाद।":" आपका स्वागत है! अगर आपको और मदद चाहिए तो कृपया बताएं।"
#         # Add more Q&A pairs here
#     }

#     print("🎙️ Q&A mode started. Type 'बंद' or 'exit' to stop.")

#     while True:
#         user_input = input("You: ").strip()
#         if not user_input:
#             continue

#         # Stop condition
#         if user_input.lower() in ["exit", "बंद"]:
#             print("Bot: धन्यवाद! Goodbye!")
#             break

#         # Respond with predefined answer if it exists
#         response = qa_dict.get(user_input)
#         if response:
#             print(f"Bot: {response}")
#         else:
#             print("Bot: Sorry, I don't have an answer for that yet.")


# if __name__ == "__main__":
#     multi_lang_bot_qna()







# this is final predefined transcription
# import os
# import datetime
# import shutil
# import string
# import difflib
# from speech_input import get_speech_input
# from voice_output import speak_hindi, speak_english

# # Predefined Q&A
# qa_dict = {
#     "Hello?": "Hello! Welcome to VERSA VOICE E-commerce Customer Support. How may I assist you today?",
#     "मेरा ऑर्डर अभी तक डिलीवर क्यों नहीं हुआ?": "कृपया मुझे आपका ऑर्डर नंबर दें, मैं स्टेटस चेक करता हूँ।",
#     "मेरा ऑर्डर नंबर 12345 है।": "धन्यवाद। आपके ऑर्डर की डिलीवरी कल तक हो जाएगी।",
#     "क्या मुझे कोई ट्रैकिंग लिंक मिलेगा?": "हाँ, ट्रैकिंग लिंक आपको आपके ईमेल पर भेज दिया जाएगा।",
#     "धन्यवाद।": "आपका स्वागत है! अगर आपको और मदद चाहिए तो कृपया बताएं।"
# }

# # --- Helper Functions ---

# def normalize_input(text):
#     """
#     Normalize the input text by stripping spaces and removing common punctuation.
#     For English, convert to lowercase. For Hindi, keep original case.
#     """
#     text = text.strip()
#     text = text.translate(str.maketrans('', '', string.punctuation))
#     return text

# def get_best_match(user_input, qa_dict, cutoff=0.6):
#     """
#     Return the best matched response from qa_dict using fuzzy matching.
#     If no close match found, return None.
#     """
#     keys = list(qa_dict.keys())
#     match = difflib.get_close_matches(user_input, keys, n=1, cutoff=cutoff)
#     if match:
#         return qa_dict[match[0]]
#     return None

# # --- Main Bot Function ---

# def multi_lang_bot_qna_voice():
#     # Get caller ID
#     caller_id = input("📞 Enter your unique caller ID: ").strip()
#     if not caller_id:
#         caller_id = datetime.datetime.now().strftime("caller_%Y%m%d_%H%M%S")

#     # Create recordings folder
#     base_dir = "recordings"
#     os.makedirs(base_dir, exist_ok=True)
#     caller_folder = os.path.join(base_dir, caller_id)
#     os.makedirs(caller_folder, exist_ok=True)

#     print(f"🎙️ Call started for caller {caller_id}")
#     print(f"🎙️ Recordings will be stored in {caller_folder}")

#     # --- Play intro automatically ---
#     intro_question = "Hello?"
#     intro_answer = qa_dict.get(intro_question)
#     if intro_answer:
#         print(f"Bot: {intro_answer}")
#         speak_english(intro_answer)

#     # Start call loop
#     while True:
#         user_input = get_speech_input(duration=7)
#         if not user_input:
#             continue

#         user_input_norm = normalize_input(user_input)
#         print(f"🗣️ You said (normalized): {user_input_norm}")

#         # Save recording
#         if os.path.exists("temp.wav"):
#             timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
#             filepath = os.path.join(caller_folder, f"call_{timestamp}.wav")
#             shutil.move("temp.wav", filepath)
#             print(f"✅ Saved recording: {filepath}")

#         # Stop if user says "बंद" or "exit"
#         if user_input_norm.lower() in ["बंद", "exit"]:
#             speak_hindi("धन्यवाद! Call ended.")
#             break

#         # Respond using fuzzy matching
#         response = get_best_match(user_input_norm, qa_dict)

#         if response:
#             print(f"Bot: {response}")
#             # Speak response (Hindi vs English)
#             if any("\u0900" <= c <= "\u097F" for c in response):
#                 speak_hindi(response)
#             else:
#                 speak_english(response)

#             # Stop automatically if question was "धन्यवाद।"
#             if "धन्यवाद" in user_input_norm:
#                 speak_hindi("Session ended. Goodbye!")
#                 break
#         else:
#             speak_hindi("माफ़ कीजिए, मैं इसका जवाब अभी नहीं दे सकती।")

# # --- Run the bot ---
# if __name__ == "__main__":
#     multi_lang_bot_qna_voice()

