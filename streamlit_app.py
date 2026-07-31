"""StudyMate AI Web UI (Streamlit)
起動: streamlit run streamlit_app.py
"""
import streamlit as st
from app.agent import build_agent_executor

st.set_page_config(page_title="StudyMate AI", page_icon="📚")
st.title("📚 StudyMate AI")
st.caption("RAG(学習ノート検索) + Agent(Web検索) ハイブリッド学習アシスタント")

if "agent" not in st.session_state:
    st.session_state.agent = build_agent_executor()
if "messages" not in st.session_state:
    st.session_state.messages = []  # [{"role": "user"/"assistant", "content": str}]

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

user_input = st.chat_input("生成AIやTransformer、RAGなどについて質問してください")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("考えています..."):
            agent_messages = [
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages
            ]
            result = st.session_state.agent.invoke({"messages": agent_messages})
            answer = result["messages"][-1].content
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
