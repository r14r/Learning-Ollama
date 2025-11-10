# Schritt 03 – Finale App
import streamlit as st, requests
from bs4 import BeautifulSoup
st.set_page_config(page_title="Web-RAG (Ollama)", page_icon="🌐", layout="wide")
st.title("🌐 Web-RAG – Webseite laden, Kontext fragen")
url = st.text_input("URL", "https://streamlit.io/")
question = st.text_input("Frage", "Worum geht es auf der Seite?")
model = st.text_input("Modell", "llama3")
max_chars = st.slider("Max. Kontext-Zeichen", 2000, 16000, 8000, 1000)
def fetch_text(u):
    html = requests.get(u, timeout=25).text
    soup = BeautifulSoup(html, "html.parser")
    parts = [t.get_text(" ", strip=True) for t in soup.find_all(["h1","h2","h3","p","li"])]
    return "\n".join(parts)
if st.button("Antwort finden"):
    try:
        import ollama
        ctx = fetch_text(url)[:max_chars]
        prompt = "Nutze den Kontext und beantworte kurz.\n\nKONTEXT:\n" + ctx + "\n\nFRAGE: " + question
        res = ollama.chat(model=model, messages=[{"role":"user","content":prompt}])
        st.subheader("Antwort"); st.write(res.get("message",{}).get("content",""))
        with st.expander("Kontext (gekürzt)"):
            st.text(ctx)
    except Exception as e:
        st.error("Web-RAG fehlgeschlagen."); st.exception(e)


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