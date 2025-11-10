# Schritt 03 – Finale App
import os, glob, numpy as np, streamlit as st
st.set_page_config(page_title="RAG TXT (FAISS)", page_icon="🧩", layout="wide")
st.title("🧩 RAG über lokale TXT-Dateien (FAISS)")
with st.expander("Setup"):
    st.markdown("- `pip install faiss-cpu ollama numpy`")
    st.markdown("- `ollama pull nomic-embed-text`")
def chunk_text(t, size, overlap):
    out=[]; i=0
    while i < len(t):
        out.append(t[i:i+size]); i += max(1, size-overlap)
    return [c.strip() for c in out if c.strip()]
docs_dir = st.text_input("Ordner mit .txt", "./docs")
chunk_size = st.slider("Chunk Size", 300, 3000, 800, 100)
chunk_overlap = st.slider("Overlap", 0, 400, 100, 10)
k = st.slider("Top-K", 1, 10, 4)
qa_model = st.text_input("QA-Modell", "llama3")
embed_model = st.text_input("Embedding-Modell", "nomic-embed-text")
if st.button("Index aufbauen"):
    try:
        import ollama, faiss
        files = glob.glob(os.path.join(docs_dir, "*.txt"))
        texts, refs = [], []
        for p in files:
            t = open(p, "r", encoding="utf-8", errors="ignore").read()
            chunks = chunk_text(t, chunk_size, chunk_overlap)
            texts += chunks; refs += [p]*len(chunks)
        if not texts: st.warning("Keine Texte gefunden."); st.stop()
        embs = [ollama.embeddings(model=embed_model, prompt=t)["embedding"] for t in texts]
        import numpy as _np
        embs = _np.array(embs, dtype="float32")
        faiss.normalize_L2(embs)
        index = faiss.IndexFlatIP(embs.shape[1]); index.add(embs)
        st.session_state.rag_txt = {"index":index,"texts":texts,"refs":refs,"embed_model":embed_model}
        st.success(f"Index erstellt: {len(texts)} Chunks.")
    except Exception as e:
        st.error("Indexierung fehlgeschlagen."); st.exception(e)
query = st.text_input("Frage", "Worum geht es in den Dokumenten?")
if st.button("Antwort generieren", disabled="rag_txt" not in st.session_state):
    try:
        import ollama, faiss, numpy as _np
        state = st.session_state.rag_txt
        q = _np.array([ollama.embeddings(model=state["embed_model"], prompt=query)["embedding"]], dtype="float32")
        faiss.normalize_L2(q)
        D,I = state["index"].search(q, k)
        ctx = "\n\n".join([state["texts"][i] for i in I[0]])
        prompt = "Beantworte die Frage kurz anhand des Kontexts.\n\nKONTEXT:\n" + ctx + "\n\nFRAGE: " + query
        res = ollama.chat(model=qa_model, messages=[{"role":"user","content":prompt}])
        st.subheader("Antwort"); st.write(res.get("message",{}).get("content",""))
    except Exception as e:
        st.error("RAG fehlgeschlagen."); st.exception(e)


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