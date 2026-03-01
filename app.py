import streamlit as st
from agent import super_agent

st.title("🤖 Age Calculator Super Agent")

# store chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# show old messages
for role, msg in st.session_state.messages:
    with st.chat_message(role):
        st.write(msg)

# user input
prompt = st.chat_input("Ask anything...")

if prompt:
    st.session_state.messages.append(("user", prompt))

    response = super_agent(prompt)

    st.session_state.messages.append(("assistant", response))

    #st.rerun() needed