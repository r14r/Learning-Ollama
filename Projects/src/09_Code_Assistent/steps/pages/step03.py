# Schritt 03 – Finale App
import streamlit as st
st.set_page_config(page_title="Ollama: Code", page_icon="💻")
st.title("💻 Code-Assistent")
model = st.text_input("Modell","codellama")
lang = st.selectbox("Sprache",["Python","JS","SQL","Bash"],0)
task = st.text_area("Aufgabe","Funktion zum Deduplizieren.")
if st.button("Code erzeugen"):
    try:
        import ollama
        sys = "Du bist ein Code-Assistent. Antworte mit Codeblöcken."
        r = ollama.chat(model=model, messages=[{"role":"system","content":sys},{"role":"user","content":f'({lang}) {task}'}])
        st.markdown(r.get("message",{}).get("content",""))
    except Exception as e:
        st.error("Fehler."); st.exception(e)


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