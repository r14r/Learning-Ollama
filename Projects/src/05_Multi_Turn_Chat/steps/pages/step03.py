# Schritt 03 – Finale App
import streamlit as st
st.set_page_config(page_title="Ollama: Multi-Turn", page_icon="🗨️")
st.title("🗨️ Multi-Turn Chat")
if "messages" not in st.session_state: st.session_state.messages=[]
model = st.text_input("Modell","llama3")
for m in st.session_state.messages: st.chat_message(m["role"]).markdown(m["content"])
msg = st.chat_input("Nachricht…")
if msg:
    st.session_state.messages.append({"role":"user","content":msg})
    st.chat_message("user").markdown(msg)
    try:
        import ollama
        res = ollama.chat(model=model, messages=st.session_state.messages)
        content = res.get("message",{}).get("content","")
        st.session_state.messages.append({"role":"assistant","content":content})
        st.chat_message("assistant").markdown(content)
    except Exception as e:
        st.error("Chat-Fehler."); st.exception(e)
if st.button("Leeren"): st.session_state.messages=[]; st.rerun()


# --- Code anzeigen ---
import pathlib
try:
    st.markdown('---')
    with st.expander("Quellcode"):
        st.code(pathlib.Path(__file__).read_text(encoding="utf-8"), language="python")
except Exception as e:
    st.warning(f'Quellcode konnte nicht geladen werden: {e}')


# --- Code anzeigen ---
import pathlib
try:
    st.markdown('---')
    with st.expander("Quellcode"):
        st.code(pathlib.Path(__file__).read_text(encoding="utf-8"), language="python")
except Exception as e:
    st.warning(f'Quellcode konnte nicht geladen werden: {e}')