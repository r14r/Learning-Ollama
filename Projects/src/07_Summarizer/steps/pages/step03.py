# Schritt 03 – Finale App
import streamlit as st
st.set_page_config(page_title="Ollama: Summarizer", page_icon="📝")
st.title("📝 Zusammenfassung")
model = st.text_input("Modell","llama3")
txt = st.text_area("Text","Streamlit ist ...")
style = st.radio("Stil",["kurz","detailliert"],index=0)
if st.button("Zusammenfassen"):
    try:
        import ollama
        r = ollama.chat(model=model, messages=[{"role":"user","content":f'Fasse {style} zusammen:\n\n{txt}'}])
        st.write(r.get("message",{}).get("content",""))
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