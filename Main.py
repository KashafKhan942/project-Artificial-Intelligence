from Frontend.GUI import (
    GraphicalUserInterface,
    SetAssistantStatus,
    ShowTextOnScreen,
    TempDirectoryPath,
    SetMicrophoneStatus,
    AnswerModifier,
    QueryModifier,
    GetMicrophoneStatus,
    GetAssistantStatus,
    GetSignMode
)

from Backend.Model import FirstLayerDMM
from Backend.RealtimeSearchEngine import realtime_ai_response
from Backend.Automation import Automation
from Backend.SpeechToText import SpeechRecognition
from Backend.Chatbot import ChatBot
from Backend.TextToSpeech import TextToSpeech
from Backend.SignLanguage import SignRecognition
from Backend.SignToCommand import map_sign_to_command

from dotenv import dotenv_values
from asyncio import run
from time import sleep
import threading
import subprocess
import json
import os

# ------------------ ENV ------------------
env_vars = dotenv_values(".env")
Username = env_vars.get("Username")
Assistantname = env_vars.get("Assistantname")

DefaultMessege = f"""{Username}: Hello {Assistantname}, how are you?
{Assistantname}: Welcome {Username}. I am doing well. How may I help you?
"""

Functions = ["open", "close", "play", "system", "content", "google search", "youtube search"]
subprocesses = []

# ------------------ CHAT INIT ------------------
def ShowDefaultChatIfNoChats():
    with open(r"Data\Chatlog.json", "r", encoding="utf-8") as file:
        if len(file.read()) < 5:
            with open(TempDirectoryPath("Database.data"), "w", encoding="utf-8") as f:
                f.write("")
            with open(TempDirectoryPath("Responses.data"), "w", encoding="utf-8") as f:
                f.write(DefaultMessege)

def ReadChatLogJson():
    with open(r"Data\Chatlog.json", "r", encoding="utf-8") as file:
        return json.load(file)

def ChatLogIntegration():
    data = ReadChatLogJson()
    formatted = ""

    for entry in data:
        role = Username if entry["role"] == "user" else Assistantname
        formatted += f"{role}: {entry['content']}\n"

    with open(TempDirectoryPath("Database.data"), "w", encoding="utf-8") as file:
        file.write(AnswerModifier(formatted))

def ShowChatOnGUI():
    with open(TempDirectoryPath("Database.data"), "r", encoding="utf-8") as file:
        data = file.read()

    if data:
        with open(TempDirectoryPath("Responses.data"), "w", encoding="utf-8") as file:
            file.write(data)

def InitialExecution():
    SetMicrophoneStatus("False")
    ShowTextOnScreen("")
    ShowDefaultChatIfNoChats()
    ChatLogIntegration()
    ShowChatOnGUI()
    

InitialExecution()

# =========================================================
# 🔥 MAIN BRAIN (VOICE + SIGN)
# =========================================================
def MainExcecution(Query=None):

    TaskExecution = False
    ImageExecution = False
    ImageGenerationQuery = ""

    # 🎤 VOICE MODE
    if Query is None:
        SetAssistantStatus("Listening...")
        Query = SpeechRecognition()

    if not Query:
        return

    ShowTextOnScreen(f"{Username}: {Query}")
    SetAssistantStatus("Thinking...")

    Decision = FirstLayerDMM(Query)

    print("\nDecision:", Decision, "\n")

    G = any(i.startswith("general") for i in Decision)
    R = any(i.startswith("realtime") for i in Decision)

    merged_query = " and ".join(
        " ".join(i.split()[1:]) for i in Decision if i.startswith(("general", "realtime"))
    )

    # -------- Automation --------
    for q in Decision:
        if not TaskExecution and any(q.startswith(f) for f in Functions):
            run(Automation(list(Decision)))
            TaskExecution = True

    # -------- AI Responses --------
    if G and R or R:
        SetAssistantStatus("Searching...")
        Answer = realtime_ai_response(QueryModifier(merged_query))
    else:
        for q in Decision:
            if q.startswith("general"):
                Answer = ChatBot(QueryModifier(q.replace("general", "")))
                break
            elif q.startswith("realtime"):
                Answer = realtime_ai_response(QueryModifier(q.replace("realtime", "")))
                break
            elif q.startswith("exit"):
                TextToSpeech("Okay, Bye!")
                os._exit(0)
        else:
            return

    ShowTextOnScreen(f"{Assistantname}: {Answer}")
    SetAssistantStatus("Answering...")
    TextToSpeech(Answer)

# =========================================================
# 🎤 VOICE THREAD
# =========================================================
def VoiceThread():
    while True:
        if GetMicrophoneStatus() == "True" and GetSignMode() == "False":
            MainExcecution()
        else:
            SetAssistantStatus("Available...")
            sleep(0.2)

# =========================================================
# ✋ SIGN THREAD
# =========================================================
def SignModeThread():
    while True:
        if GetSignMode() == "True":
            SetAssistantStatus("✋ Detecting Sign...")
            sign = SignRecognition()

            if sign:
                command = map_sign_to_command(sign)
                if command:
                    ShowTextOnScreen(f"Sign Detected: {sign}")
                    SetAssistantStatus("Executing Command...")
                    MainExcecution(command)

            sleep(1)
        else:
            sleep(0.3)

# =========================================================
# 🚀 GUI THREAD
# =========================================================
def GUIThread():
    GraphicalUserInterface()

# =========================================================
# 🔥 START APP
# =========================================================
if __name__ == "__main__":
    threading.Thread(target=VoiceThread, daemon=True).start()
    threading.Thread(target=SignModeThread, daemon=True).start()
    GUIThread()
