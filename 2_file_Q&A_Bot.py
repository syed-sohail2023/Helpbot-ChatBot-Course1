import streamlit as st
from google import genai
st.logo("data:image/jpeg;base64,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",size="large")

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


st.title("File Q&A with Helpbot Gemini Bot ")
st.caption("Chat with your uploaded Files or Articles")
st.info(f"Currently using: {model}")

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

uploaded_file=st.file_uploader("Upload your File/Article here.",type=None)

## initializing the session state for chat

if "messages" not in st.session_state:
    st.session_state.messages =[]

if "article_text" not in st.session_state:
    st.session_state.article_text = ""
    
    
    ## if a new file is uploaded , read and store the article/file
    
if uploaded_file:
    if uploaded_file.name.endswith(".pdf"):
        pdf_reader = PdfReader(BytesIO(uploaded_file.getvalue()))
        article = "\n".join(page.extract_text() or "" for page in pdf_reader.pages)

    else:
        article = uploaded_file.getvalue().decode("utf-8")

    st.session_state.article_text = article
        

            
if uploaded_file:
    if not any(msg["role"] == "assistant" for msg in st.session_state.messages):
        st.session_state.messages.append({
            "role": "assistant",
            "content": "Article Uploaded! You can now ask me questions about it."
        })

     
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

prompt = st.chat_input("Ask something...")

if prompt:

    if st.session_state.article_text.strip():

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        st.chat_message("user").write(prompt)

        chat_prompt = f"""You are an AI assistant helping explain and summarize an article.

        Here is the article:
        {st.session_state.article_text}

        My question is: {prompt}"""

        chat = client.chats.create(model=model_name)
        response = chat.send_message(chat_prompt)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response.text
        })

        st.chat_message("assistant").write(response.text)

    else:
        st.warning("Please upload a file or article first.")
    