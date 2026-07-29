import pyttsx3
import speech_recognition as sr
import threading
import time
from text_reading import TextReading
from object_detection import ObjectDetection

# Global flag to control program flow
feature_running = False
mode_change_thread = None

# Initialize the text-to-speech engine
engine = pyttsx3.init()

# Function to speak text using pyttsx3
def speak(text):
    global engine
    try:
        engine.say(text)
        engine.runAndWait()
    except RuntimeError as e:
        if 'run loop already started' in str(e):
            pass
    except ReferenceError:
        print("Warning: Weakly-referenced object no longer exists in pyttsx3.")

# Listen for voice commands
def listen_for_command(silent=False):
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for command...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio).lower()
        print(f"Command received: {command}")
        return command
    except sr.UnknownValueError:
        if not silent:
            speak("Sorry, I did not understand the command.")
        return None
    except sr.RequestError:
        if not silent:
            speak("Sorry, there was a problem with the speech recognition service.")
        return None

# Function to listen for "change mode"
def listen_for_mode_change():
    global feature_running, mode_change_thread
    while feature_running:
        command = listen_for_command(silent=True)
        if command and "change mode" in command:
            speak("Please wait while closing the feature.")
            time.sleep(2)
            feature_running = False
            break
        time.sleep(0.5)
    mode_change_thread = None

# Start the text reading feature
def start_text_reading(camera_id=0):
    global feature_running
    feature_running = True
    text_reader = TextReading(camera_id)
    text_reader.run()
    feature_running = False
    # Optionally, add kill_camera() method to TextReading class if needed
    #text_reader.kill_camera()

def start_object_detection(camera_id=0):
    global feature_running
    feature_running = True
    object_detector = ObjectDetection(camera_id)
    object_detector.detect_objects()  # This will block until object detection is complete
    feature_running = False
    object_detector.close_camera()  # Use close_camera instead of kill_camera

# Main loop to process commands
if __name__ == "__main__":
    try:
        speak ('Welcome to Envision Specs Glasses Please Specify the mode')
        while True:
            if not feature_running:
                command = listen_for_command()

                if command:
                    if "text reading" in command:
                        speak("Starting text reading.")
                        feature_thread = threading.Thread(target=start_text_reading)
                        feature_thread.start()

                        if mode_change_thread is None:
                            mode_change_thread = threading.Thread(target=listen_for_mode_change)
                            mode_change_thread.start()

                    elif "object detection" in command:
                        speak("Starting object detection.")
                        feature_thread = threading.Thread(target=start_object_detection)
                        feature_thread.start()

                        if mode_change_thread is None:
                            mode_change_thread = threading.Thread(target=listen_for_mode_change)
                            mode_change_thread.start()

                    else:
                        speak("Sorry, I did not understand the command.")
                else:
                    time.sleep(2)
            else:
                time.sleep(2)

    except KeyboardInterrupt:
        feature_running = False
        if mode_change_thread is not None:
            mode_change_thread.join()
        print("Exiting program.")
