# Drowsiness Detection System
#### Video Demo: https://youtu.be/MDXFa4ZoErQ

#### Description:
This project is a **Drowsiness Detection System** developed for CS50P. It uses Computer Vision to monitor the user's eyes and triggers an alert if signs of fatigue are detected.

**How it works:**
* It uses **OpenCV** to access the camera.
* It utilizes **MediaPipe** to detect facial landmarks.
* It calculates the **Eye Aspect Ratio (EAR)** to determine if the eyes are closed.
* If the EAR is below a certain threshold for a specific time, a **"DROWSINESS ALERT!"** is displayed.

**Project Files:**
* `project.py`: The main program.
* `test_project.py`: Contains tests for the EAR function.
* `requirements.txt`: Lists the necessary libraries.
