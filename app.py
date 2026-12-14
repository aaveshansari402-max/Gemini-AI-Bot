
import streamlit as st
from dotenv import load_dotenv
from google import genai
import os
import time

# Load API key
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")

# Page settings
st.set_page_config(
    page_title="Gemini AI Bot",
    page_icon="✨",
    layout="wide"
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Check API key
if not API_KEY:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()

# Gemini client
client = genai.Client(api_key=API_KEY)

# Holographic theme CSS
st.markdown("""
<style>
.stApp {
    background:
    radial-gradient(circle at 10% 10%, #dff8ff 0%, transparent 35%),
    radial-gradient(circle at 90% 20%, #eadfff 0%, transparent 35%),
    linear-gradient(135deg, #f8fdff, #f4f0ff);
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1050px;
    padding-top: 2rem;
}

.hero {
    text-align: center;
    padding: 28px;
    border-radius: 25px;
    background: linear-gradient(
        120deg,
        rgba(255,255,255,.85),
        rgba(220,245,255,.75),
        rgba(239,225,255,.85)
    );
    border: 1px solid rgba(120,180,255,.4);
    box-shadow: 0 8px 35px rgba(100,130,220,.13);
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    font-weight: 800;
    background: linear-gradient(90deg,#168bd8,#8464e8,#20bfc9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.hero p {
    color: #66758d;
    font-size: 16px;
}

.stChatMessage {
    background: rgba(255,255,255,.72);
    border: 1px solid rgba(135,180,255,.3);
    border-radius: 18px;
    box-shadow: 0 5px 20px rgba(100,130,220,.08);
    padding: 12px;
    margin-bottom: 12px;
}

.stChatInput textarea {
    border: 2px solid #b9d9ff !important;
    border-radius: 18px !important;
    background: rgba(255,255,255,.9) !important;
}

.stButton button {
    border-radius: 12px;
    border: 1px solid #a9caff;
    background: linear-gradient(90deg,#d8f4ff,#eadfff);
    color: #405a9b;
    font-weight: bold;
}

.stButton button:hover {
    border-color: #8d83ef;
    color: #6654c8;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## ✨ GEMINI AI BOT")
    st.write("Your personal AI assistant")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.caption("Powered by Google Gemini AI")
    st.caption("Holographic Edition 💎")

# Website heading
st.markdown("""
<div class="hero">
    <h1>✧ GEMINI AI BOT ✧</h1>
    <p>Your Intelligent Holographic AI Assistant</p>
    <p>Ask anything. Learn anything. Create anything.</p>
</div>
""", unsafe_allow_html=True)

# Display old messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("✨ Ask Gemini anything...")

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("✨ Gemini is thinking..."):

            try:
                conversation = ""

                for msg in st.session_state.messages:
                    if msg["role"] == "user":
                        conversation += "User: " + msg["content"] + "\n"
                    else:
                        conversation += "Assistant: " + msg["content"] + "\n"

                answer = None

                # Retry system
                for attempt in range(3):
                    try:
                        response = client.models.generate_content(
                            model="gemini-3.5-flash-lite",
                            contents=conversation
                        )

                        answer = response.text or "No response received."
                        break

                    except Exception as e:
                        error_text = str(e).upper()

                        if attempt < 2 and (
                            "503" in error_text or
                            "UNAVAILABLE" in error_text
                        ):
                            time.sleep(2 ** attempt)
                        else:
                            raise

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Error: {e}")
