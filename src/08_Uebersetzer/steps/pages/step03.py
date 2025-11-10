# Schritt 03 – Finale App
import streamlit as st
st.set_page_config(page_title="Ollama: Übersetzer", page_icon="🌐")
st.title("🌐 Übersetzer")
model = st.text_input("Modell","llama3")
src = st.selectbox("Von",["de","en","fr","es"],0)
tgt = st.selectbox("Nach",["en","de","fr","es"],1)
txt = st.text_area("Text","Guten Morgen!")
if st.button("Übersetzen"):
    try:
        import ollama
        r = ollama.chat(model=model, messages=[{"role":"user","content":f'Übersetze {src}->{tgt}: {txt}'}])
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