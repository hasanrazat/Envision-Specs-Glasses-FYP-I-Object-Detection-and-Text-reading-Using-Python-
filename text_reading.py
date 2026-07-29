import cv2
import pytesseract
import pyttsx3
import threading
import time

class TextReading:
    def __init__(self, camera_id=0):
        self.camera_id = camera_id
        self.speak_engine = pyttsx3.init()
        self.speak_lock = threading.Lock()  # Lock for thread-safe text-to-speech
        pytesseract.pytesseract.tesseract_cmd = '/usr/bin/tesseract'
        self.previous_text = None  # Store the last spoken text to avoid repetition

    def detect_text(self, frame):
        """Detect text in the frame using Tesseract OCR."""
        data = pytesseract.image_to_data(frame, output_type=pytesseract.Output.DICT)
        return data

    def draw_boxes(self, frame, data):
        """Draw bounding boxes around detected text."""
        for i in range(len(data['text'])):
            if int(data['conf'][i]) > 60:  # Confidence threshold
                (x, y, w, h) = (data['left'][i], data['top'][i], data['width'][i], data['height'][i])
                cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    def speak_message(self, message):
        """Speak the given message using pyttsx3."""
        if message and isinstance(message, str):
            with self.speak_lock:  # Ensure thread-safe access to the speech engine
                try:
                    sentences = message.split('.')
                    for sentence in sentences:
                        sentence = sentence.strip()
                        if sentence:
                            self.speak_engine.say(sentence)
                            self.speak_engine.runAndWait()
                except Exception as e:
                    print(f"Error speaking message: {e}")

    def close_camera(self, cap):
        """Close the camera and destroy all OpenCV windows."""
        if cap.isOpened():
            cap.release()
        cv2.destroyAllWindows()

    def run(self):
        """Main function to capture frames from the camera and perform text reading."""
        cap = cv2.VideoCapture(self.camera_id)
        if not cap.isOpened():
            self.speak_message("Unable to access the camera.")
            return

        while True:
            ret, frame = cap.read()
            if not ret:
                self.speak_message("Failed to grab frame.")
                break

            # Process each frame for text detection
            data = self.detect_text(frame)
            recognized_text = ' '.join(data['text']).strip()  # Join all recognized text

            # Draw boxes around detected text
            self.draw_boxes(frame, data)

            # Speak recognized text if it is different from the previous text
            if recognized_text and recognized_text != self.previous_text:
                self.speak_message(recognized_text)
                self.previous_text = recognized_text  # Update the previous text

            # Resize the frame for better window size
            height, width = frame.shape[:2]
            new_width = 640  # Desired width
            new_height = int((new_width / width) * height)  # Maintain aspect ratio
            resized_frame = cv2.resize(frame, (new_width, new_height))

            # Display the resized frame with detected text and bounding boxes
            cv2.imshow("Text Reading", resized_frame)

            # Check for the 'q' key to exit the loop
            if cv2.waitKey(1) & 0xFF == ord('q'):
                self.speak_message("Exiting text reading mode.")
                break

            # Optional: Add a small delay to avoid rapid looping
            time.sleep(0.1)

        self.close_camera(cap)  # Close the camera and windows

if __name__ == "__main__":
    reader = TextReading(camera_id=0)
    reader.run()
