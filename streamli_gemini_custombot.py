import os

import streamlit as st
from langchain.chat_models import init_chat_model
from langchain_core.messages import HumanMessage

os.environ["GEMINI_API_KEY"] = "AQ.Ab8RN6I--SOuq0BGVa7KWH6X996wE9jR54smW9v3PBYe7hbxWQ"
model = init_chat_model(
    "gemini-3.1-flash-lite",
    model_provider="google_genai",
)

st.set_page_config(page_title="Giri Bot", page_icon="🤖")

st.markdown(
    """
    <style>
    .bot-logo {
        text-align: center;
        font-size: 120px;
        line-height: 1;
        margin-bottom: 0;
    }
    .bot-title {
        text-align: center;
        font-size: 42px;
        font-weight: 700;
        margin-top: 10px;
        margin-bottom: 30px;
    }
    div[data-testid="stFormSubmitButton"] > button {
        font-size: 32px !important;
        height: 70px !important;
        min-height: 70px !important;
        padding: 10px 20px !important;
    }
    div[data-testid="stTextInput"] input {
        height: 70px !important;
        font-size: 20px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="bot-logo">🤖</div>', unsafe_allow_html=True)
st.markdown('<div class="bot-title">I am Giri your help assistance</div>', unsafe_allow_html=True)

with st.form("prompt_form", clear_on_submit=False):
    col1, col2 = st.columns([8, 2])
    with col1:
        user_input = st.text_input("Ask me anything:", placeholder="",)
    with col2:
        send = st.form_submit_button("📤 Send", use_container_width=True)

if send and user_input:
    with st.spinner("Generating Response..."):
        response = model.invoke([HumanMessage(content=user_input)])
        st.success("Success")
        st.write("### Response:")
        st.write(response.text)
