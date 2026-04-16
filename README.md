🔐 Face Recognition Login System

A real-time face recognition system for authentication built using Python, Tkinter, and OpenCV.
This project was developed independently as part of hands-on learning in GUI development and computer vision.

🚀 Features
👤 Face-based login authentication
🖼️ Image matching using OpenCV
🪪 Automatic ID card generation
🧩 Desktop GUI built with Tkinter
📁 Local image-based user database
🛠️ Tech Stack
Python
Tkinter – GUI development
OpenCV – Face detection & recognition

📂 Project Structure
project/
│── main.py
│── simple_facerec.py
│── Data.txt
│── images/          # User images (named by person)
│── imp_images/      # Assets (icons, etc.)
│── logo_D11_icon.ico
│── README.md

⚙️ How It Works
User images are stored in the images/ folder (filename = user name).
The system captures a face using the webcam.
OpenCV processes and compares it with stored images.
If a match is found:
User is authenticated
ID card is generated

▶️ How to Run
pip install opencv-python
python main.py
📌 Requirements
Python 3.x
OpenCV
Webcam

🎯 Learning Objective

This project was built from scratch as a self-learning exercise, focusing on:

Understanding GUI application structure
Integrating frontend (Tkinter) with backend logic
Applying computer vision using OpenCV
Designing and organizing a complete project independently
🔮 Future Improvements
Add database integration (MySQL / Firebase)
Improve recognition accuracy using deep learning models
Add user registration interface
Enhance UI/UX design