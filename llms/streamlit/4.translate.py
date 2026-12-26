# streamlit run 4.translate.py

import streamlit as st
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage, SystemMessage

model = init_chat_model("gemini-3.5-flash-lite", model_provider="google_genai")

st.title("English to Telugu Translator")


# display textbox
prompt = st.text_input("Enter english message", "")
if len(prompt) > 0:
    response = model.invoke([SystemMessage(content="Translate english to telugu and given only telugu text without any details"),
                             HumanMessage(content = prompt)])
    st.write(response.content[0]['text'], unsafe_allow_html=True)

        