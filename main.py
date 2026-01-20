import pyttsx3
import speech_recognition as sr
import datetime
import os
import eel
import cv2
from requests import get
import wikipedia
import webbrowser
import pywhatkit
import sys
import psutil
import pyautogui
import pyperclip
import screen_brightness_control as sbc
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

eel.init("www")  


engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(text):
    engine.say(text)
    engine.runAndWait()

def wish():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good morning")
    elif 12 <= hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")
    speak("Hello Arpan, I am Jarvis. How can I help you?")

# Convert speech to text
def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        try:
            audio = r.listen(source, timeout=3, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            speak("I didn't hear anything. Please try again.")
            return "None"

    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
    except Exception:
        speak("Say that again please...")
        return "None"

    return query

# Open camera
def open_camera():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        speak("Sorry, I could not access your camera.")
        return

    speak("Opening camera. Press ESC to exit.")
    while True:
        ret, img = cap.read()
        if not ret:
            speak("Failed to open camera feed.")
            break
        cv2.imshow('Webcam', img)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

# Expose function to HTML
@eel.expose
def process_command(command):
    query = command.lower()
    print(f"Received from frontend: {query}")

    try:
        if "open notepad" in query:
            os.startfile("notepad.exe")
            response = "Opening Notepad."

        elif "open command prompt" in query:
            os.system("start cmd")
            response = "Opening Command Prompt."

        elif "open camera" in query:
            open_camera()
            response = "Camera opened."

        elif "ip address" in query:
            ip = get('https://api.ipify.org').text
            response = f"Your IP address is {ip}."

        elif "wikipedia" in query:
            try:
                results = wikipedia.summary(query.replace("wikipedia", ""), sentences=2)
                response = f"According to Wikipedia: {results}"
            except:
                response = "Sorry, could not find results on Wikipedia."

        elif "open youtube" in query:
            webbrowser.open("https://www.youtube.com")
            response = "Opening YouTube."

        elif "open google" in query:
            webbrowser.open("https://www.google.com")
            response = "Opening Google."

        elif "send message" in query:
            pywhatkit.sendwhatmsg("+917307952754", "This is a test message", 9, 58)
            response = "Message scheduled."

        elif "play song" in query:
            pywhatkit.playonyt("har ek pal")
            response = "Playing song on YouTube."

        elif "shutdown" in query:
            speak("Shutting down the system.")
            os.system("shutdown /s /t 1")
            response = "System is shutting down."

        elif "restart" in query:
            speak("Restarting the system.")
            os.system("shutdown /r /t 1")
            response = "System is restarting."

        elif "sleep" in query:
            speak("Putting the system to sleep.")
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
            response = "System is going to sleep."

        elif "battery" in query:
            battery = psutil.sensors_battery()
            percent = battery.percent
            response = f"Battery is at {percent} percent."

        elif "cpu" in query:
            usage = psutil.cpu_percent(interval=1)
            response = f"CPU usage is at {usage} percent."

        elif "ram" in query or "memory" in query:
            memory = psutil.virtual_memory()
            response = f"RAM usage is at {memory.percent} percent."

        elif "increase volume" in query:
            pyautogui.press("volumeup", presses=5)
            response = "Increasing volume."

        elif "decrease volume" in query:
            pyautogui.press("volumedown", presses=5)
            response = "Decreasing volume."

        elif "mute" in query:
            pyautogui.press("volumemute")
            response = "Muting volume."

        elif "brightness" in query:
            sbc.set_brightness(70)
            response = "Brightness set to 70 percent."

        elif "open calculator" in query:
            os.system("calc")
            response = "Opening Calculator."

        elif "open paint" in query:
            os.system("mspaint")
            response = "Opening Paint."

        elif "open file explorer" in query:
            os.system("explorer")
            response = "Opening File Explorer."

        elif "read clipboard" in query:
            content = pyperclip.paste()
            response = f"Clipboard contains: {content}"

        elif "create folder" in query:
            folder_name = "New_Folder"
            path = os.path.join(os.getcwd(), folder_name)
            os.makedirs(path, exist_ok=True)
            response = f"Folder named {folder_name} created."

        elif "delete folder" in query:
            folder_name = "New_Folder"
            path = os.path.join(os.getcwd(), folder_name)
            if os.path.exists(path):
                os.rmdir(path)
                response = f"Folder {folder_name} deleted."
            else:
                response = f"No such folder found."

        elif "kill task" in query:
            os.system("taskkill /f /im notepad.exe")
            response = "Notepad process killed."

        elif "check network" in query:
            interfaces = psutil.net_if_addrs()
            response = "Connected network interfaces are: " + ", ".join(interfaces.keys())

        elif "exit" in query or "quit" in query:
            speak("Goodbye sir!")
            eel.close_window()
            sys.exit()

        else:
            response = "Sorry, I didn't understand that."

    except Exception as e:
        response = f"An error occurred: {str(e)}"

    speak(response)
    return response

# Start the GUI
if __name__ == "__main__":
    wish()
    eel.start("index.html", size=(800, 600))
