import streamlit as st
from src.chatbot import get_response
from src.memory import ChatMemory

# Page config
st.set_page_config(
    page_title = "SmartAI Agent",
    page_icon = "image/ai.png",
    layout = "centered"
)

# Initialize memory
if "memory" not in st.session_state:
    st.session_state.memory  = ChatMemory()

#Title
st.title("Smart AI Professional Assistant")

st.markdown("Your Personal AI ChatBot")

# Clear Button
if st.button("🗑️ Clear Chat"):
    st.session_state.memory.clear()

# Display chat history
for chat in st.session_state.memory.get_history():

    with st.chat_message("user"):
        st.write(chat["user"])
    with st.chat_message("assistant"):
        st.write(chat["Bot"])

# User Input
user_input = st.chat_input("Type Your Message....")

if user_input:
    # Show user message
    with st.chat_message("user"):
        st.write(user_input)
    # Generate Response
    response = get_response(user_input)

    # Show bot message

    with st.chat_message("assistant"):
        st.write(response)
    
    # Save to Memory
    st.session_state.memory.add(user_input,response)