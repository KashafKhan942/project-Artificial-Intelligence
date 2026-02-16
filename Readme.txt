🤖 Jarvis AI Assistant (PyQt5 + OpenAI)

A modern AI Virtual Assistant Desktop Application built using Python, PyQt5, and OpenAI API.

This project features a beautiful animated GUI, voice interaction, sign mode support, real-time streaming responses, and persistent chat memory.

🚀 Features

🎨 Modern Fullscreen PyQt5 GUI

🤖 OpenAI GPT-powered chatbot

🎤 Voice Mode

✋ Sign Mode Toggle

💬 Real-time streaming responses

🧠 Persistent conversation memory (JSON-based)

🖥️ Custom frameless window with draggable top bar

🎞️ Animated assistant (GIF integration)

📂 File-based backend communication system

🏗️ Project Structure
📁 Project Root
│
├── chatbot.py              # OpenAI chatbot logic
├── gui.py                  # PyQt5 GUI interface
├── .env                    # Environment variables
│
├── 📁 Data
│   └── ChatLog.json        # Stores conversation history
│
├── 📁 Frontend
│   ├── 📁 Files
│   │   ├── Mic.data
│   │   ├── Status.data
│   │   └── Responses.data
│   │
│   └── 📁 Graphics
│       ├── Jarvis.gif
│       ├── Mic_on.png
│       ├── Mic_off.png
│       └── UI icons

⚙️ Technologies Used

Python 3.10+

PyQt5 (GUI Framework)

OpenAI API

JSON (Chat Memory)

Dotenv (.env configuration)

Streaming API responses

🔑 Environment Setup

Create a .env file in the root directory:

Username=YourName
Assistantname=Jarvis
OPENAI_API_KEY=your_openai_api_key_here

📦 Installation
git clone https://github.com/yourusername/jarvis-ai-assistant.git
cd jarvis-ai-assistant
pip install -r requirements.txt


If you don’t have a requirements file:

pip install pyqt5 openai python-dotenv

▶️ How to Run
1️⃣ Start GUI
python gui.py

2️⃣ Run Chatbot (Console Mode)
python chatbot.py

🧠 How It Works

User input is captured (voice or text).

Query is formatted and combined with:

System prompt

Real-time date & time

Previous chat history

OpenAI API generates a streaming response.

Response is:

Displayed in GUI

Saved in ChatLog.json

Stored in temporary files for UI update

🖥️ GUI Overview

Home Screen

Animated Jarvis

Mic toggle

Sign mode toggle

Chat Screen

Live conversation window

Status updates (Listening, Translating, etc.)

Streaming text output

🗂️ Memory Management

Conversation history is stored in:

Data/ChatLog.json


If an error occurs, the memory resets automatically.

🎯 Future Improvements

Token limit optimization

Dark/Light theme switch

Conversation export feature

Multi-language support

Voice-to-text improvement

Cloud-based memory storage

📌 Why This Project?

This project demonstrates:

API integration

Real-time streaming

Desktop GUI development

State management

File-based inter-process communication

Clean project architecture

👩‍💻 Author

Developed by Ayesha
AI Virtual Assistant Project

📜 License

This project is for educational and portfolio purposes.