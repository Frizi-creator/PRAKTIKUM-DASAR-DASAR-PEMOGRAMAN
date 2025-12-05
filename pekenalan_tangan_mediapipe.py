import cv2
import mediapipe as mp
import pyttsx3
import threading

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)

engine = pyttsx3.init()
engine.setProperty('rate', 170) 

def speak_text(text):
    def _speak():
        engine.say(text)
        engine.runAndWait()
    threading.Thread(target=_speak).start()

text_intro = "Halo, nama saya Frizi Kaban. Saya Alumni dari SMA NEGERI 6 PADANGSIDIMPUAN. Senang bertemu dengan Anda!"
text_display = text_intro

cap = cv2.VideoCapture(0)

x_pos = 640
font = cv2.FONT_HERSHEY_SIMPLEX
font_scale = 0.8
font_color = (255, 255, 255)  
outline_color = (0, 0, 0)    
thickness = 2
speed = 3

spoken = False
show_text = False

print("Arahkan tangan ke kamera untuk memulai...")

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        show_text = True
        if not spoken:
            speak_text(text_intro)
            spoken = True

        for handLms in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(frame, handLms, mp_hands.HAND_CONNECTIONS)
    else:
        show_text = False

    if show_text:
        x_pos -= speed
        if x_pos < -len(text_display) * 15:
            x_pos = frame.shape[1]

        y_pos = frame.shape[0] - 30

        cv2.putText(frame, text_display, (x_pos, y_pos), font, font_scale, outline_color, thickness + 2, cv2.LINE_AA)

        cv2.putText(frame, text_display, (x_pos, y_pos), font, font_scale, font_color, thickness, cv2.LINE_AA)
    else:
        cv2.putText(frame, "Arahkan tangan ke kamera untuk mulai...",
                    (40, frame.shape[0] - 40), font, 0.8, (0, 255, 255), 2, cv2.LINE_AA)

    cv2.imshow("Perkenalan Diri - MediaPipe + Suara", frame)

    if cv2.waitKey(5) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
