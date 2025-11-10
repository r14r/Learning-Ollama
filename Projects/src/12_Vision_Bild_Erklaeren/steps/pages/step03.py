# Schritt 03 – Finale App
import streamlit as st, base64
st.set_page_config(page_title="Vision (Ollama)", page_icon="🖼️")
st.title("🖼️ Vision – Bild erklären")
with st.expander("Setup"):
    st.markdown("- `ollama pull llava` **oder** `ollama pull llama3.2-vision`")
    st.markdown("- `pip install ollama pillow`")
model = st.text_input("Vision-Modell", "llava")
img = st.file_uploader("Bild", type=["png","jpg","jpeg"])
prompt = st.text_area("Aufgabe", "Beschreibe das Bild kurz.")
if st.button("Analysieren"):
    if not img: st.warning("Bitte Bild hochladen.")
    else:
        try:
            import ollama
            data = img.read()
            b64 = base64.b64encode(data).decode("utf-8")
            res = ollama.chat(model=model, messages=[{"role":"user","content":prompt,"images":[b64]}])
            st.subheader("Antwort"); st.write(res.get("message",{}).get("content",""))
            st.image(data, use_column_width=True)
        except Exception as e:
            st.error("Vision fehlgeschlagen."); st.exception(e)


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