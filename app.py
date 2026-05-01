import streamlit as st
import requests
import speech_recognition as sr

st.title("🤝 Intelligent Personal Assistant")

st.subheader("What can your personal assistant do?")
st.markdown("""
1. Answer questions on various topics.   
2. Arrange Calendar events and meetings.  
3. Read your emails and send replies, can even summarize them for you.
4. Manage your tasks and to-do lists.
5. Take quick notes for you.
6. Track your expenses and budgeting.
""")

st.subheader("💬Saarthi AI -Ready when you are 😊")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- Text input option ---
user_message = st.chat_input("Type your message")

# --- Speech input option ---
audio_file = st.audio_input("🎤 Or record your voice")

if audio_file is not None:
    recognizer = sr.Recognizer()
    with sr.AudioFile(audio_file) as source:
        audio = recognizer.record(source)
        try:
            user_message = recognizer.recognize_google(audio)
            st.write("You said:", user_message)
        except Exception as e:
            st.error(f"Speech recognition failed: {e}")

# --- Send message if available ---
if user_message:
    with st.chat_message("user"):
        st.markdown(user_message)
        st.session_state.messages.append({"role": "user", "content": user_message})

    response = requests.post(
        "http://localhost:5678/webhook/296faf98-0d59-4613-a97a-f61d2d42a325",
        json={"message": user_message}
    )

    data = response.json()
    if isinstance(data, list) and len(data) > 0:
        ai_response = data[0].get("output", "⚠️ No response from assistant")
    elif isinstance(data, dict):
        ai_response = data.get("output", "⚠️ No response from assistant")
    else:
        ai_response = "⚠️ Unexpected response format from webhook"

    with st.chat_message("assistant"):
        st.markdown(ai_response)
        st.session_state.messages.append({"role": "assistant", "content": ai_response})
