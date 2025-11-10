# Schritt 03 – Finale App
import streamlit as st
st.set_page_config(page_title="Ollama: Verbindung & Modelle", page_icon="🔌")
st.title("🔌 Ollama – Verbindung testen & Modelle anzeigen")
st.info("Starte Ollama: `ollama serve`. Installiere Client: `pip install ollama`.")
try:
    import ollama
    st.success("Ollama-Client importiert.")
    try:
        models = ollama.list().get("models", [])
        st.subheader("Modelle")
        if not models: st.info("Noch keine Modelle. Beispiel: `ollama pull llama3`.")
        for m in models: st.write("-", m.get("name","?"))
    except Exception as e:
        st.error("Konnte Modelle nicht listen."); st.exception(e)
except Exception as e:
    st.error("`ollama` nicht installiert."); st.exception(e)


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