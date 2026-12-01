# greetings
# date
# time
# bye 
# random num


import speech_recognition as sr
import pyttsx3
import datetime
import random

def speech(text, language='en'):
    engine=pyttsx3.init()
    engine.setProperty("rate",150)
    voices=engine.getProperty("voices")
    if language=="en":
        engine.setProperty("voices",voices[0].id)
    else:
        engine.setProperty("voices",voices[1].id)
    engine.say(text)
    engine.runAndWait()

def speech_to_text():
    recognizer=sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListenting...")
        audio=recognizer.listen(source)

    try:
        text=recognizer.recognize_google(audio,language="en-US")
        print(f"You:{text}")
        return text 
    except sr.UnknownValueError:
        print("could not understand your voice!")

    except sr.RequestError as e:
        print(f"API error: {e}")

def get_response(text):

    now= datetime.datetime.now()

    if "hello" in text:
        return "Hello! How can I assist you?"
    elif "How are you?" in text:
        return "I am fine, and you?"
    elif "I am fine" in text:
        return "That's nice! How can I help you?"
    elif "time" in text:
        return f"The time is {now.strftime('%H:%M')}"
    elif "date" in text:
        return f"Today's date is {now.strftime('%d %B %Y')}"
    elif "random" in text:
        return f"Your Random number is {random.randint(1,100)}"
    elif "thank you" in text:
        return f"You're welcome!"
    elif "bye" in text or "goodbye" in text:
        return "Goodbye!! Have a nice day"
    else:
        return "Sorry, I don't understand"

def main():

    speech("Hello! Welcome to Voicee!")
    print("Voicee: Hello! Welcome to Voicee!")

    speech("Let's talk!")
    print("Voicee: Let's talk!")

    while True:
        text= speech_to_text()

        if text:
            response= get_response(text)

            print(f"voicee:{response}")
            speech(response)

            if "bye" in text or "goodbye" in text:
                break

if __name__ == "__main__":
    main()