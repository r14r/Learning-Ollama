# Schritt 03 – Finale App
import streamlit as st
st.set_page_config(page_title="Ollama: Params", page_icon="🎛️")
st.title("🎛️ Systemprompt & Parameter")
model = st.text_input("Modell","llama3")
sys = st.text_area("System","Du bist prägnant.")
usr = st.text_area("User","Unterschied Streamlit vs Flask?")
temp = st.slider("temperature",0.0,2.0,0.7,0.1)
top_p = st.slider("top_p",0.0,1.0,0.9,0.05)
if st.button("Antwort"):
    try:
        import ollama
        r = ollama.chat(model=model, messages=[{"role":"system","content":sys},{"role":"user","content":usr}], options={"temperature":temp,"top_p":top_p})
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