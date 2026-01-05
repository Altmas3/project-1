import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrery

#pip install pocketsphinx

recognizer = sr.Recognizer()
# engine = pyttsx3.init()

# def speak(text):
#     engine.say(text)
#     engine.runAndWait()
#     engine.stop()


def speak(text):
    # try:
        engine = pyttsx3.init()       # har baar naya engine init
        engine.say(text)
        engine.runAndWait()
        engine.stop()
    # except Exception as e:
    #     print(f"TTS Error: {e}")


def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://www.google.com/")
    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com/")
    elif "open off" in c.lower():
        webbrowser.open("https://chat.aifiesta.ai/")
    # elif "open apple" in c.lower():
    #     webbrowser.open("https://chatgpt.com/")
    elif "open apple" in c.lower():
        webbrowser.open("https://web.whatsapp.com/")

    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibrery.music[song]
        webbrowser.open(link)

if __name__ == "__main__" :
    speak("Initializing banana...")
    while True:
            # listen for the wake word "banana.."
            # obtain audio from the microphone
        r = sr.Recognizer()


        print("Recognizing...")
        # recognize speech using Sphinx   [ is not undersatnd this my sound ]
        try:
            with sr.Microphone() as source:
                print("Listening....")
                audio = r.listen(source , timeout=2 , phrase_time_limit=1)

            word = r.recognize_google(audio)
            if(word.lower() == "banana"):
                speak("Ya....")
                #Listen for command
                with sr.Microphone() as source:
                    print("Active banana....")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    print(command)
                    processCommand(command)

        except Exception as e:
            print("Error; {0}".format(e))




# chatGPT

# import speech_recognition as sr
# import webbrowser
# import pyttsx3
# import musicLibrery


# recognizer = sr.Recognizer()

# def speak(text):
#     try:
#         engine = pyttsx3.init()       # har baar naya engine init
#         engine.say(text)
#         engine.runAndWait()
#         engine.stop()
#     except Exception as e:
#         print(f"TTS Error: {e}")

# def processCommand(c):
#     if "open google" in c.lower():
#         webbrowser.open("https://www.google.com/")
#     elif "open youtube" in c.lower():
#         webbrowser.open("https://www.youtube.com/")
#     elif "open facebook" in c.lower():
#         webbrowser.open("https://www.facebook.com/")

#     elif c.lower().startswith("play"):
#         song = c.lower().split(" ")[1]
#         link = musicLibrery.music[song]
#         webbrowser.open(link)



# if __name__ == "__main__":
#     speak("Initializing banana...")

#     while True:
#         try:
#             with sr.Microphone() as source:
#                 print("Listening for wake word...")
#                 recognizer.adjust_for_ambient_noise(source)
#                 audio = recognizer.listen(source)

#             word = recognizer.recognize_google(audio)
#             print(f"Heard: {word}")

#             if "banana" in word.lower():    # better check
#                 print("Wake word detected!")
#                 speak("Ya")                  # 👉 ab yahan bolna chahiye

#                 # now command suno
#                 with sr.Microphone() as source:
#                     print("Active banana... listening for command")
#                     recognizer.adjust_for_ambient_noise(source)
#                     command_audio = recognizer.listen(source, timeout=2, phrase_time_limit=4)

#                 command = recognizer.recognize_google(command_audio)
#                 print(f"Command: {command}")
#                 processCommand(command)

#         # except sr.WaitTimeoutError:
#         #     print("Timeout: no speech")
#         # except sr.UnknownValueError:
#         #     print("Could not understand speech")
#         # except sr.RequestError as e:
#         #     print(f"API Error: {e}")
#         except Exception as e:
#             print(f"General Error: {e}")

#  meri likhavat

'''import speech_recognition as sr
import webbrowser
import pyttsx3

recognizer = sr.Recognizer()


def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def processtime(word):
    if "open google" in word.lower() :
        webbrowser.open("https://www.google.com/")
    elif "open youtube" in word.lower():
        webbrowser.open("https://www.youtube.com/")

if __name__ == "__main__" :

    speak("initilizing apple")

while True :

    r = sr.Recognizer()

    print("recognizer...")

    try:
        with sr.Microphone() as source:
            print("Listening ...")
            audio = r.listen(source , timeout = 2 , phrase_time_limit = 1)

        word = r.recognize_google(audio)
        if  word.lower() == "apple" :
                speak("ya")
                with sr.Microphone() as source :
                    print("Active Apple")
                    audio = r.listen(source , timeout=2 , phrase_time_limit=1)
                    command = r.recognize_google(audio)


                    processtime(command)

    except sr.UnknownValueError:
            print("Sphinx could not understand audio")
    except sr.RequestError as e:
            print("Sphinx error; {0}".format(e))'''