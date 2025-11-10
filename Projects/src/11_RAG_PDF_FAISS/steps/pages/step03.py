# Schritt 03 – Finale App
import os, glob, numpy as np, streamlit as st
st.set_page_config(page_title="RAG PDF (FAISS)", page_icon="📚", layout="wide")
st.title("📚 RAG über PDFs (FAISS)")
with st.expander("Setup"):
    st.markdown("- `pip install faiss-cpu pymupdf ollama numpy`")
    st.markdown("- `ollama pull nomic-embed-text`")
def chunk_text(t, size, overlap):
    out=[]; i=0
    while i < len(t):
        out.append(t[i:i+size]); i += max(1, size-overlap)
    return [c.strip() for c in out if c.strip()]
def pdf_texts(folder):
    import fitz
    texts, paths = [], []
    for p in glob.glob(os.path.join(folder, "*.pdf")):
        try:
            doc = fitz.open(p)
            txt = "\n".join([page.get_text() for page in doc])
            texts.append(txt); paths.append(p)
        except Exception:
            pass
    return texts, paths
pdf_dir = st.text_input("Ordner mit PDFs", "./pdfs")
chunk_size = st.slider("Chunk Size", 300, 3000, 900, 100)
chunk_overlap = st.slider("Overlap", 0, 400, 120, 10)
k = st.slider("Top-K", 1, 10, 4)
qa_model = st.text_input("QA-Modell", "llama3")
embed_model = st.text_input("Embedding-Modell", "nomic-embed-text")
if st.button("Index aufbauen"):
    try:
        import ollama, faiss
        raw, paths = pdf_texts(pdf_dir)
        texts, refs = [], []
        for pth, t in zip(paths, raw):
            chunks = chunk_text(t, chunk_size, chunk_overlap)
            texts += chunks; refs += [pth]*len(chunks)
        if not texts: st.warning("Keine PDF-Texte gefunden."); st.stop()
        embs = [ollama.embeddings(model=embed_model, prompt=t)["embedding"] for t in texts]
        import numpy as _np
        embs = _np.array(embs, dtype="float32")
        faiss.normalize_L2(embs)
        index = faiss.IndexFlatIP(embs.shape[1]); index.add(embs)
        st.session_state.rag_pdf = {"index":index,"texts":texts,"refs":refs,"embed_model":embed_model}
        st.success(f"Index erstellt: {len(texts)} Chunks aus {len(paths)} PDFs.")
    except Exception as e:
        st.error("Indexierung fehlgeschlagen."); st.exception(e)
question = st.text_input("Frage", "Welche Kernaussagen gibt es?")
if st.button("Antwort generieren", disabled="rag_pdf" not in st.session_state):
    try:
        import ollama, faiss, numpy as _np
        state = st.session_state.rag_pdf
        q = _np.array([ollama.embeddings(model=state["embed_model"], prompt=question)["embedding"]], dtype="float32")
        faiss.normalize_L2(q)
        D,I = state["index"].search(q, k)
        ctx = "\n\n".join([state["texts"][i] for i in I[0]])
        prompt = "Antworte präzise anhand des Kontexts. Falls unklar, sage es.\n\nKONTEXT:\n" + ctx + "\n\nFRAGE: " + question
        res = ollama.chat(model=qa_model, messages=[{"role":"user","content":prompt}])
        st.subheader("Antwort"); st.write(res.get("message",{}).get("content",""))
        with st.expander("Quellen"):
            for idx in I[0]: st.write("-", state["refs"][idx])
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