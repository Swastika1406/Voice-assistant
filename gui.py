
# ==========================================
# MODERN AI VOICE ASSISTANT GUI
# ==========================================

# Install first:
# pip install customtkinter
# pip install SpeechRecognition
# pip install pyttsx3==2.90
# pip install pywhatkit
# pip install wikipedia
# pip install pyaudio

import customtkinter as ctk
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import pywhatkit
import wikipedia
import threading

# ==========================================
# APP SETTINGS
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ==========================================
# VOICE ENGINE
# ==========================================

engine = pyttsx3.init()

voices = engine.getProperty('voices')

engine.setProperty('voice', voices[1].id)

engine.setProperty('rate', 170)

# ==========================================
# MAIN WINDOW
# ==========================================

app = ctk.CTk()

app.geometry("950x650")

app.title("AI Voice Assistant")

app.configure(fg_color="#070B14")

running = False

# ==========================================
# TITLE
# ==========================================

title = ctk.CTkLabel(
    app,
    text="AI Voice Assistant",
    font=("Segoe UI", 38, "bold"),
    text_color="#ffffff"
)

title.pack(pady=20)

# ==========================================
# STATUS LABEL
# ==========================================

status_label = ctk.CTkLabel(
    app,
    text="🎤 Idle",
    font=("Segoe UI", 24, "bold"),
    text_color="#00FFD1"
)

status_label.pack(pady=10)

# ==========================================
# CLOCK
# ==========================================

clock_label = ctk.CTkLabel(
    app,
    text="",
    font=("Segoe UI", 18),
    text_color="#8ea6ff"
)

clock_label.pack()

def update_clock():

    current_time = datetime.datetime.now().strftime("%I:%M:%S %p")

    clock_label.configure(text=current_time)

    app.after(1000, update_clock)

update_clock()

# ==========================================
# CHAT FRAME
# ==========================================

chat_frame = ctk.CTkFrame(
    app,
    width=850,
    height=350,
    corner_radius=20,
    fg_color="#111827"
)

chat_frame.pack(pady=20)

# ==========================================
# CHAT BOX
# ==========================================

chat_box = ctk.CTkTextbox(
    chat_frame,
    width=800,
    height=320,
    font=("Consolas", 15),
    corner_radius=15,
    fg_color="#1E293B",
    text_color="white"
)

chat_box.pack(padx=20, pady=15)

chat_box.insert("end", "Assistant Started...\n")

# ==========================================
# SPEAK FUNCTION
# ==========================================

def speak(text):

    chat_box.insert("end", f"\nAssistant: {text}\n")

    chat_box.see("end")

    try:

        engine.stop()

        engine.say(text)

        engine.runAndWait()

    except Exception as e:

        print("Voice Error:", e)

# ==========================================
# LISTEN FUNCTION
# ==========================================

listener = sr.Recognizer()

def take_command():

    try:

        with sr.Microphone() as source:

            status_label.configure(
                text="🎤 Listening...",
                text_color="#FF4D6D"
            )

            listener.adjust_for_ambient_noise(source)

            audio = listener.listen(source)

            status_label.configure(
                text="🎤 Recognizing...",
                text_color="#FFD60A"
            )

            command = listener.recognize_google(audio)

            command = command.lower()

            chat_box.insert("end", f"\nYou: {command}\n")

            chat_box.see("end")

            status_label.configure(
                text="🎤 Idle",
                text_color="#00FFD1"
            )

            return command

    except:

        status_label.configure(
            text="🎤 Idle",
            text_color="#00FFD1"
        )

        return ""

# ==========================================
# MAIN ASSISTANT
# ==========================================

def assistant():

    global running

    speak("Hello. Voice assistant started.")

    while running:

        command = take_command()

        if command == "":
            continue

        # ==================================
        # STOP
        # ==================================

        if "stop" in command or "exit" in command:

            speak("Goodbye")

            running = False

            break

        # ==================================
        # HELLO
        # ==================================

        elif "hello" in command:

            speak("Hello. How can I help you?")

        # ==================================
        # TIME
        # ==================================

        elif "time" in command:

            current_time = datetime.datetime.now().strftime("%I:%M %p")

            speak("Current time is " + current_time)

        # ==================================
        # DATE
        # ==================================

        elif "date" in command:

            current_date = datetime.datetime.now().strftime("%d %B %Y")

            speak("Today's date is " + current_date)

        # ==================================
        # GOOGLE
        # ==================================

        elif "open google" in command:

            speak("Opening Google")

            webbrowser.open("https://www.google.com")

           

        # ==================================
        # YOUTUBE
        # ==================================

        elif "open youtube" in command:

            speak("Opening YouTube")

            webbrowser.open("https://www.youtube.com")
        # ==================================
        # PLAY SONG
        # ==================================

        elif "play" in command:

            song = command.replace("play", "")

            speak("Playing " + song)

            pywhatkit.playonyt(song)

        # ==================================
        # WIKIPEDIA
        # ==================================

        elif "who is" in command:

            person = command.replace("who is", "")

            speak("Searching Wikipedia")

            try:

                info = wikipedia.summary(person, sentences=2)

                speak(info)

            except:

                speak("No information found")

        # ==================================
        # DEFAULT
        # ==================================

        else:

            speak("Sorry, I did not understand.")

# ==========================================
# BUTTON FUNCTIONS
# ==========================================

def start_assistant():

    global running

    if not running:

        running = True

        thread = threading.Thread(target=assistant)

        thread.daemon = True

        thread.start()

def stop_assistant():

    global running

    running = False

    speak("Assistant stopped")

def clear_chat():

    chat_box.delete("1.0", "end")

# ==========================================
# BUTTON FRAME
# ==========================================

button_frame = ctk.CTkFrame(
    app,
    fg_color="transparent"
)

button_frame.pack(pady=20)

# ==========================================
# START BUTTON
# ==========================================

start_button = ctk.CTkButton(
    button_frame,
    text="▶ Start",
    command=start_assistant,
    width=160,
    height=50,
    corner_radius=15,
    font=("Segoe UI", 18, "bold"),
    fg_color="#00C853",
    hover_color="#00E676"
)

start_button.grid(row=0, column=0, padx=20)

# ==========================================
# STOP BUTTON
# ==========================================

stop_button = ctk.CTkButton(
    button_frame,
    text="■ Stop",
    command=stop_assistant,
    width=160,
    height=50,
    corner_radius=15,
    font=("Segoe UI", 18, "bold"),
    fg_color="#D50000",
    hover_color="#FF1744"
)

stop_button.grid(row=0, column=1, padx=20)

# ==========================================
# CLEAR BUTTON
# ==========================================

clear_button = ctk.CTkButton(
    button_frame,
    text="🗑 Clear",
    command=clear_chat,
    width=160,
    height=50,
    corner_radius=15,
    font=("Segoe UI", 18, "bold"),
    fg_color="#2962FF",
    hover_color="#448AFF"
)

clear_button.grid(row=0, column=2, padx=20)

# ==========================================
# FOOTER
# ==========================================

footer = ctk.CTkLabel(
    app,
    text="Built with Python + CustomTkinter",
    font=("Segoe UI", 12),
    text_color="gray"
)

footer.pack(side="bottom", pady=10)

# ==========================================
# RUN APP
# ==========================================

app.mainloop()