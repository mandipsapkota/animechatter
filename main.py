import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv
import os

load_dotenv()  # reads .env into environment
# 1. Page Configuration & Persona
st.set_page_config(page_title="Anime Chat", page_icon="🎎")
st.title("Talk to [Character Name]")

# Define the Anime Character Persona
CHARACTER_PROMPT = """You are [Character Name] from [Anime]. 
Your personality is [e.g., cold but secretly kind / energetic / stoic].
Strictly stay in character. Use their specific vocabulary and quirks.

Current conversation:
{history}
Human: {input}
AI:"""

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# 2. Initialize LangChain in Session State
# This ensures the AI's memory doesn't reset every time you click a button
if "conversation" not in st.session_state:
    llm = ChatOpenAI(model="gpt-3.5-turbo", api_key=OPENAI_API_KEY)
    
    st.session_state.memory = ConversationBufferMemory()
    
    prompt_template = PromptTemplate(
        input_variables=["history", "input"], 
        template=CHARACTER_PROMPT
    )
    
    st.session_state.conversation = ConversationChain(
        llm=llm,
        prompt=prompt_template,
        memory=st.session_state.memory
    )

if "messages" not in st.session_state:
    st.session_state.messages = []

# 3. Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. Chat Input Logic
if prompt := st.chat_input("Type your message..."):
    # User message
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Generate Character Response
    with st.chat_message("assistant"):
        response = st.session_state.conversation.predict(input=prompt)
        st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})