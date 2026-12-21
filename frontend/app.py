import streamlit as st
import requests
import time
import os

# Page configuration
st.set_page_config(
    page_title="SupportDesk AI",
    page_icon="🤖",
    layout="wide"
)

# API configuration
API_URL = st.secrets.get(
    "API_URL",
    os.getenv(
        "API_URL",
        "http://127.0.0.1:8000"
    )
).rstrip("/")

# Debug: Check which backend URL is being used
st.write("Connected API URL:", API_URL)


# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #101827;
}

header[data-testid="stHeader"] {
    background-color: #101827;
}

section[data-testid="stSidebar"] {
    background-color: #172235;
}

.block-container {
    max-width: 950px;
    padding-top: 2rem;
}

.main-title {
    font-size: 32px;
    font-weight: 700;
    color: #F1F5F9;
}

.subtitle {
    color: #94A3B8;
    font-size: 15px;
}

.status {
    background-color: #123B32;
    color: #4ADE80;
    padding: 7px 13px;
    border-radius: 20px;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:
    st.title("🤖 SupportDesk AI")
    st.caption("AI-powered customer assistance")

    st.divider()

    st.subheader("About")
    st.write(
        "Get help with orders, cancellations, "
        "refunds and customer support tickets."
    )

    st.divider()

    st.subheader("Demo Order IDs")
    st.code("ORD101\nORD102\nORD103\nORD104")

    if st.button("Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()


# Main header
col1, col2 = st.columns([3, 1])

with col1:
    st.markdown(
        '<div class="main-title">Customer Support</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">How can we help you today?</div>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        '<div style="text-align:right; padding-top:12px">'
        '<span class="status">● Online</span></div>',
        unsafe_allow_html=True
    )

st.divider()


# Welcome message
if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.write(
            "Hello! I'm your AI support assistant. "
            "I can help you check orders, cancel orders, "
            "track refunds and create support tickets."
        )


# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# Chat input
user_input = st.chat_input("Ask me anything about your order...")

if user_input:

    # Save current user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("AI assistant is thinking..."):

            try:
                start_time = time.time()

                response = requests.post(
                    f"{API_URL}/chat",
                    json={
                        "message": user_input,
                        "history": st.session_state.messages[:-1]
                    },
                    timeout=60
                )

                response.raise_for_status()

                bot_reply = response.json()["response"]

                response_time = time.time() - start_time

                print(f"Response time: {response_time:.2f} seconds")

                st.caption(
                    f"Response time: {response_time:.2f} seconds"
                )

            except requests.exceptions.RequestException as e:
                print(f"API Error: {e}")

                bot_reply = (
                    "Unable to connect to the support server. "
                    "Please try again."
                )

            except (ValueError, KeyError):
                bot_reply = (
                    "The support server returned an invalid response. "
                    "Please try again."
                )

            st.write(bot_reply)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": bot_reply
    })
