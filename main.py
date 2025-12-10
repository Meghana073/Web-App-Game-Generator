import streamlit as st
import langchain
from langchain_google_genai import ChatGoogleGenerativeAI
import dotenv
from dotenv import load_dotenv
import subprocess
import sys
import os


load_dotenv()

os.environ["GOOGLE_API_KEY"] = os.getenv("GEM")

st.title("AI - Powered Web App/Game Generator")


if "mode" not in st.session_state:
    st.session_state.mode = None


col1, col2 = st.columns(2)
with col1:
    if st.button("Create App"):
        st.session_state.mode = "app"

with col2:
    if st.button("Create Game"):
        st.session_state.mode = "game"


#App Generator
if st.session_state.mode == "app":
    st.header("App Generator")

    inp1 = st.text_area("Type Here")

    if st.button("Generate App"):
        model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

        system_prompt_app = (
            "You are an expert Python Tkinter application generator. "
            "Your task is to generate a complete, fully functional Python program using Tkinter based on the user's request. "
            "Rules: "
            "1. Output ONLY pure Python code. "
            "2. Do not include explanations, comments, markdown, or backticks. "
            "3. The code must be fully runnable with imports, window, widgets, functions, and mainloop. "
            "4. Include advanced logic if requested. "
            "5. Never return partial code. Only full Tkinter apps."
        )

        messages = [
            ("system", system_prompt_app),
            ("user", inp1),
        ]

        result = model.invoke(messages)

        # Save the generated app
        with open("app.py", "w") as file:
            file.write(result.content)

        subprocess.run([sys.executable, "app.py"])


#Game Generator
if st.session_state.mode == "game":
    st.header("Game Generator")

    inp2 = st.text_area("Type Here")

    if st.button("Generate Game"):
        model = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

        message = [("system", "You are an expert Python game developer specializing in Pygame. "
            "Generate a fully functional game in Python using Pygame based strictly on the user's request. "
            "Rules: "
            "1. Output ONLY pure Python code. "
            "2. No explanations or markdown. "
            "3. Code must be fully runnable with pygame initialized, game loop, events, drawing, and quit logic. "
            "4. Use placeholder shapes unless assets are requested. "
            "5. Include all mechanics requested by the user."),
            ("user", inp2),]

        result = model.invoke(message)

        with open("game.py", "w") as file:
            file.write(result.content.strip("```python"))
        
        subprocess.run([sys.executable, "game.py"])
