# Schritt 03 – Finale App
import streamlit as st
st.set_page_config(page_title="Ollama: Streaming", page_icon="📡")
st.title("📡 Streaming")
model = st.text_input("Modell", "llama3")
prompt = st.text_area("Eingabe", "Gib 3 Tipps zu Streamlit.")
if st.button("Stream starten"):
    try:
        import ollama
        ph = st.empty(); text=""
        for chunk in ollama.chat(model=model, messages=[{"role":"user","content":prompt}], stream=True):
            delta = chunk.get("message",{}).get("content","")
            if delta: text += delta; ph.markdown(text)
    except Exception as e:
        st.error("Streaming fehlgeschlagen."); st.exception(e)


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