import streamlit as st
from langgraph_backend_db import chatbot, retrieve_all_threads
from langchain_core.messages import HumanMessage
import uuid

#utility functions
def generate_unique_thread_id():
    thread_id = uuid.uuid4()
    return str(thread_id)

def reset_chat():
    thread_id = generate_unique_thread_id()
    st.session_state["thread_id"] = thread_id
    add_chat_thread(st.session_state["thread_id"])
    st.session_state["message_history"] = []

def add_chat_thread(thread_id):
    if thread_id not in st.session_state['chat_threads']:
        st.session_state['chat_threads'].append(thread_id)
    return thread_id

def load_conversation(thread_id):
    state = chatbot.get_state(config={"configurable": {"thread_id": thread_id}})
    return state.values.get("messages", [])


if "message_history" not in st.session_state:
    st.session_state["message_history"] = []

if "thread_id" not in st.session_state:
    st.session_state["thread_id"] = generate_unique_thread_id()

if 'chat_threads' not in st.session_state:
    st.session_state['chat_threads'] = retrieve_all_threads()

add_chat_thread(st.session_state["thread_id"])
 




# Sidebar UI
st.sidebar.title("LangChain Chatbot")
if st.sidebar.button("New Chat"):
    reset_chat()
st.sidebar.header("Model Configuration")

for thread_id in st.session_state['chat_threads']:
   if st.sidebar.button(str(thread_id)):
    st.session_state['thread_id'] = thread_id
    messages = load_conversation(thread_id)

    temp_message_dict = []
    for message in messages:
        if isinstance(message, HumanMessage):
            role='user'
        else:
            role = 'assistant'
        temp_message_dict.append({'role':role,'content':message.content})
    st.session_state["message_history"] = temp_message_dict
    



# Load the conversation history
for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.text(message["content"])

user_input = st.chat_input("Enter your message")

if user_input:
    # Add user message to history and display it
    st.session_state["message_history"].append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.text(user_input)

    config = {"configurable": {"thread_id": st.session_state["thread_id"]}}
    with st.chat_message("assistant"):
        ai_message = st.write_stream(
            message_chunk.content
            for message_chunk, metadata in chatbot.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config=config,
                stream_mode="messages",
            )
            if message_chunk.content
        )
    st.session_state["message_history"].append({"role": "assistant", "content": ai_message})
