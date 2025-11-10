import streamlit as st
st.set_page_config(page_title="Schritt 02", page_icon="2️⃣")
st.title("Schritt 02 – Kern-Idee (Mini)")
st.info("Das vollständige Feature ist in Schritt 03 implementiert.")



# --- Code anzeigen ---
import pathlib
try:
    st.markdown('---')
    with st.expander("Quellcode"):
        st.code(pathlib.Path(__file__).read_text(encoding="utf-8"), language="python")
except Exception as e:
    st.warning(f'Quellcode konnte nicht geladen werden: {e}')