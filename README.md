✋ AI Hand Gesture Air Drawing

A real-time AI-powered virtual air drawing application that allows users to draw on the screen using hand gestures.
The system tracks the user’s index finger using MediaPipe and draws a green line in the air just like a virtual pen — no mouse, no touch.

This project demonstrates computer vision, hand landmark detection, and real-time interaction using Python.

🚀 Features

🖐️ Real-time hand tracking

✍️ Draw in the air using index finger

⏸️ Automatic pause when fingers pinch

🧹 Clear drawing with a key press

🎥 Live webcam feed

📈 FPS counter for performance

⌨️ Keyboard-controlled exit (Q / ESC)

🛠️ Tech Stack

Python 3.11

OpenCV

MediaPipe

NumPy

🧠 How It Works

The webcam captures live video frames.

MediaPipe detects 21 hand landmarks.

The position of the index finger tip is tracked.

Distance between index finger and thumb determines:

DRAW mode → finger open

PAUSE mode → fingers pinched

Drawing is rendered on a transparent canvas and merged with the live video.

🎮 Controls
Action	Control
Draw	Open index finger
Pause	Pinch index & thumb
Clear Screen	C
Exit	Q or ESC
▶️ How to Run (Windows CMD)
1️⃣ Clone or Download the Project
git clone https://github.com/your-username/AI-Hand-Gesture-Air-Drawing.git
cd AI-Hand-Gesture-Air-Drawing

2️⃣ Install Required Libraries
pip install opencv-python mediapipe numpy

3️⃣ Run the Application
py -3.11 air_drawing.py

📸 Output

A window opens showing the webcam feed

Moving your index finger draws a green line

Drawing pauses automatically when fingers come close

Press Q or ESC to exit safely

📁 Project Structure
AI-Hand-Gesture-Air-Drawing/
│
├── air_drawing.py
├── README.md

💡 Use Cases

🎓 College mini-project

🧪 Computer Vision practice

🤖 AI & ML demonstrations

🖌️ Touchless drawing applications

🎥 Interactive demos

🔮 Future Enhancements

Multiple colors using gestures

Save drawing as image

Gesture-based undo/redo

Neon / glow drawing effects

Multi-hand support

⭐ Acknowledgements

Google MediaPipe

OpenCV Community

📜 License

This project is open-source and free to use for educational purposes.
