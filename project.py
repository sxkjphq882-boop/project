
import cv2
import mediapipe as mp
import numpy as np


mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

def get_ear(landmarks, eye_points):
    p2_p6 = np.linalg.norm(np.array([landmarks[eye_points[1]].x, landmarks[eye_points[1]].y]) - 
                           np.array([landmarks[eye_points[5]].x, landmarks[eye_points[5]].y]))
    p3_p5 = np.linalg.norm(np.array([landmarks[eye_points[2]].x, landmarks[eye_points[2]].y]) - 
                           np.array([landmarks[eye_points[4]].x, landmarks[eye_points[4]].y]))
    p1_p4 = np.linalg.norm(np.array([landmarks[eye_points[0]].x, landmarks[eye_points[0]].y]) - 
                           np.array([landmarks[eye_points[3]].x, landmarks[eye_points[3]].y]))
    return (p2_p6 + p3_p5) / (2.0 * p1_p4)
cap = cv2.VideoCapture(0)
COUNTER = 0

with mp_face_mesh.FaceMesh(refine_landmarks=True) as face_mesh:
    while cap.isOpened():
        success, frame = cap.read()
        if not success: break

    
        black_frame = np.zeros(frame.shape, dtype=np.uint8)
        results = face_mesh.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

        if results.multi_face_landmarks:
            for face_landmarks in results.multi_face_landmarks:
                
                mp_drawing.draw_landmarks(image=black_frame, landmark_list=face_landmarks,
                                          connections=mp_face_mesh.FACEMESH_TESSELATION)

                
                left_eye = [33, 160, 158, 133, 153, 144]
                ear = get_ear(face_landmarks.landmark, left_eye)

                if ear < 0.2: 
                    COUNTER += 1
                    if COUNTER >= 20:
                        cv2.putText(black_frame, "DROWSINESS ALERT!", (50, 100), 
                                    cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)
                else:
                    COUNTER = 0

        cv2.imshow('Privacy-Safe Test', black_frame)
        if cv2.waitKey(1) & 0xFF == ord('q'): break

cap.release()
cv2.destroyAllWindows()