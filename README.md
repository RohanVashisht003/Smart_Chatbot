# Smart Chatbot (LangChat)

A lightweight, stateful conversational AI web app built with **LangGraph**, **Streamlit**, and **Cloudflare Workers AI**

## Features
- **Stateful Conversations:** Uses LangGraph's `StateGraph` and `InMemorySaver` checkpointer to maintain multi-turn conversation context.
- **Fast Serverless Inference:** Powered by Meta's Llama 3.1 8B Instruct model via Cloudflare Workers AI's OpenAI-compatible API.
- **Clean Chat Interface:** Built with Streamlit's native chat components (`st.chat_message` and `st.chat_input`) for a responsive, real-time chat experience.
- **Easy Deployment:** Lightweight architecture with zero local GPU requirements—ready to deploy on Streamlit Community Cloud, Render, or any server.

## Tech Stack
- **Frontend:** Streamlit
- **Orchestration & Memory:** LangGraph, LangChain
- **LLM Provider:** Cloudflare Workers AI 
- **Configuration:** `python-dotenv`


