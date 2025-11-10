# Schritt 03 – Finale App
import streamlit as st, json
st.set_page_config(page_title="Ollama: JSON", page_icon="🧾")
st.title("🧾 JSON-Extraktion")
model = st.text_input("Modell","llama3")
schema = st.text_area("Schema-Hinweis","Extrahiere name, email als JSON.")
text = st.text_area("Text","Kontakt: Max, max@example.com.")
if st.button("Extrahieren"):
    try:
        import ollama
        prompt = schema + "\n---\n" + text + "\n---\nNur JSON zurückgeben."
        r = ollama.chat(model=model, messages=[{"role":"user","content":prompt}])
        raw = r.get("message",{}).get("content","{}")
        st.code(raw, language="json")
        try: st.json(json.loads(raw))
        except: st.info("Kein valides JSON – Schema strikter formulieren.")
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