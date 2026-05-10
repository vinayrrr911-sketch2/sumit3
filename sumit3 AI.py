import streamlit as st
import google.generativeai as genai
from gtts import gTTS
import os

# API Setup
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])
model = genai.GenerativeModel('models/gemini-2.5-flash')

st.title("🤖 Sumit AI")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Chat history dikhane ke liye
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Aapka sawal kya hai?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # AI Response
    try:
        response = model.generate_content(f"Tum Sumit ho, ek smart AI. Hindi mein jawab do: {prompt}")
        ans = response.text

        with st.chat_message("assistant"):
            st.markdown(ans)

        st.session_state.messages.append({"role": "assistant", "content": ans})
              # Voice (Optional)
        tts = gTTS(text=ans, lang='hi')
        tts.save("speech.mp3")
        st.audio("speech.mp3")

    except Exception as e:
        st.error(f"Error: {e}")
