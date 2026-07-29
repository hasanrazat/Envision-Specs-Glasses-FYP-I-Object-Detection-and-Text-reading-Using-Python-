# Envision-Specs-Glasses-FYP-I-Object-Detection-and-Text-reading-Using-Python-
"Envision Specs is a lightweight, wearable device that helps blind individuals recognize nearby objects and read text in real time. Using an integrated camera and earpiece, it captures live images, identifies objects, and delivers audio feedback. Built-in OCR converts printed text to speech, letting users read books, signs, and documents."

Key components and their purposes are:
•	Raspberry Pi 4 Model B: Acts as the central processing unit, handling image processing, object detection, and voice output.
•	USB Webcam: Captures real-time video feed for object detection and text recognition.
•	Ultrasonic Sensor: Detects obstacles and provides distance-based feedback via voice instructions.
•	Voice Command Module: Processes the user's voice commands to switch between different modes (e.g., text reading, navigation, object detection).
•	Headphones: Provide real-time audio feedback, including reading text aloud or guiding the user based on detected obstacles.

Python Libraries that we used are:
OpenCV
Pytesseract
pyttsx

We used yolo3 and ssd_mobilenet_v3_large_coco_2020_01_14 models in our first phase of FYP.
