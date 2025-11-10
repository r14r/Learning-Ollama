# Schritt 03 – Finale App
import streamlit as st
st.set_page_config(page_title="Ollama: Chat", page_icon="💬")
st.title("💬 Einfacher Chat")
model = st.text_input("Modell", "llama3")
prompt = st.text_area("Eingabe", "Erkläre Streamlit kurz.")
if st.button("Antwort holen"):
    try:
        import ollama
        res = ollama.chat(model=model, messages=[{"role":"user","content":prompt}])
        st.write(res.get("message",{}).get("content","(leer)"))
    except Exception as e:
        st.error("Fehler beim Chat."); st.exception(e)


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