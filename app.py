import streamlit as st
from dialogue_manager import DialogueManager

st.set_page_config(page_title="Group 28 | Irrigation Assistant", page_icon="🌱")
st.title("🌱 Irrigation Scheduling Assistant")
st.caption("Group 28 · BITS Pilani WILP · Conversational AI Assignment 1")
st.info("Educational prototype using synthetic data and illustrative rules. Not professional agronomic advice.")
if "bot" not in st.session_state:
    st.session_state.bot = DialogueManager()
if "messages" not in st.session_state:
    st.session_state.messages = [{"role":"assistant","content":"Hello! Tell me your crop, field area, soil moisture (%) and forecast. You can provide details over multiple messages."}]
with st.sidebar:
    st.header("Session")
    if st.button("Start a new conversation"):
        st.session_state.bot = DialogueManager()
        st.session_state.messages = [{"role":"assistant","content":"New conversation. Which crop are you growing?"}]
        st.rerun()
    st.caption("Supported demo crops: tomato, rice, wheat, maize, cotton, potato, sugarcane.")
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
if prompt := st.chat_input("Describe your field or ask a follow-up..."):
    st.session_state.messages.append({"role":"user","content":prompt})
    answer = st.session_state.bot.handle_message(prompt)
    st.session_state.messages.append({"role":"assistant","content":answer})
    st.rerun()
