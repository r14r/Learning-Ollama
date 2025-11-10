# Schritt 03 – Finale App
import streamlit as st
st.set_page_config(page_title="Whisper", page_icon="🎙️")
st.title("🎙️ Audio-Transkription (Stub)")
st.info("Installiere `openai-whisper` oder `faster-whisper` für echte Transkription.")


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