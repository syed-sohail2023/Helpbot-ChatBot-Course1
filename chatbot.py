
import streamlit as st
from google import genai
st.logo("https://stream-blog-v2.imgix.net/blog/wp-content/uploads/002ca257ce319da4a11f5f923fd950a1/Blog-mar435-2400x1350px.png?auto=format&auto=compress",size="large")

st.sidebar.title("Bot Settings")

with st.sidebar:
    model=st.selectbox(
        "Select your Model",
        ["Gemini 3.5 Flash-Lite","Gemini 3.1 Flash-Lite","Gemini 3.6 Flash"]
    )
    
    user_api_key = st.text_input(
        "Enter your Gemini API Key (Optional)",
        type="password",
        help="Leave empty to use the default API key."
    )


st.title("Helpbot Chatbot")
st.caption("Hello from Gemini Bot from ChatBot.")
st.info(f"Currently using: {model}")

# Gemini connection

if user_api_key:
    api_key = user_api_key
else:
    api_key = st.secrets["GEMINI_API_KEY"]
    
    model_mapping = {
    "Gemini 3.5 Flash-Lite": "gemini-3.5-flash-lite",
    "Gemini 3.1 Flash-Lite": "gemini-3.1-flash-lite",
    "Gemini 3.6 Flash": "gemini-3.6-flash"}
    model_name = model_mapping[model]
    
client = genai.Client(api_key=api_key)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! How can I assist you today?"}
    ]

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Single chat input
prompt = st.chat_input(
    "Ask me anything...",
    key="helpbot_unique_input_2026"
)

if prompt:
    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    try:
        # Send message to Gemini
        response = client.models.generate_content(
            model=model_name,
            contents=prompt
        )

        answer = response.text

        # Display assistant response
        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

        with st.chat_message("assistant"):
            st.write(answer)

    except Exception as e:
        st.warning("Gemini is temporarily busy. Please try again in a moment.")

       
    