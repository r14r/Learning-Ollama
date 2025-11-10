import os
import re
import streamlit as st

st.set_page_config(
    page_title="Ollama Lernkurs – Navigation", page_icon="🗂️", layout="wide"
)

BASE = os.path.dirname(__file__)
PROJECTS_DIR = os.path.join(BASE, "src")

PHASE_LABELS = [
    "🛠️ Phase 1 – Setup & Basics",
    "💬 Phase 2 – Chat UX",
    "📊 Phase 3 – Strukturierte Ausgaben",
    "🧠 Phase 4 – NLU Tasks",
    "📚 Phase 5 – RAG",
    "🖼️ Phase 6 – Vision",
    "🤖 Phase 7 – Tools & Agents",
]

PHASE_MAP = {
    "01": PHASE_LABELS[0],
    "02": PHASE_LABELS[0],
    "03": PHASE_LABELS[0],
    "04": PHASE_LABELS[0],
    "05": PHASE_LABELS[1],
    "06": PHASE_LABELS[2],
    "07": PHASE_LABELS[3],
    "08": PHASE_LABELS[3],
    "09": PHASE_LABELS[3],
    "10": PHASE_LABELS[4],
    "11": PHASE_LABELS[4],
    "12": PHASE_LABELS[5],
    "13": PHASE_LABELS[6],
    "14": PHASE_LABELS[6],
    "15": PHASE_LABELS[6],
    "16": PHASE_LABELS[6],
}

def _home():
    st.title("🗂️ Streamlit + Ollama – Mini-Apps")
    st.caption(
        "Links: Navigation nach Phasen • Suche zum Filtern • Direktes Laden der app.py"
    )
    st.divider()
    st.markdown("- `ollama serve` starten • Modelle via `ollama pull ...` holen")
    st.markdown("- Jede Projektseite lädt `projects/<Name>/app.py` direkt.")
    st.markdown("- Pro Projekt gibt es **Steps** unter `projects/<Name>/steps/`.")


if not hasattr(st, "navigation"):
    st.error("Diese Streamlit-Version unterstützt `st.navigation` nicht.")
else:
    st.sidebar.header("🔎 Suche")
    query = st.sidebar.text_input("Filter (Name/Nummer/Phase)", "").strip().lower()

    items = []
    for name in sorted(os.listdir(PROJECTS_DIR)):
        p = os.path.join(PROJECTS_DIR, name)
        app_file = os.path.join(p, "app.py")
        if os.path.isdir(p) and os.path.isfile(app_file):
            num, _, slug = name.partition("_")
            nice = slug.replace("_", " ") if slug else name
            phase = PHASE_MAP.get(num, "Sonstiges")
            title = f"{nice}"
            items.append(
                {
                    "name": name,
                    "num": num,
                    "nice": nice,
                    "phase": phase,
                    "title": title,
                    "app_file": app_file,
                }
            )

    def matches(it, q):
        if not q:
            return True
        blob = f"{it['title']} {it['phase']} {it['name']}".lower()
        return q in blob

    items = [it for it in items if matches(it, query)]

    pages = {"🏠 Übersicht": [st.Page(page=_home, title="Übersicht")]}

    for phase in PHASE_LABELS:
        group = []
        for it in items:
            if it["phase"] != phase:
                continue
            url_path = (
                "p"
                + re.sub(r"\D", "", it["num"])
                + "-"
                + re.sub(r"[^a-z0-9]+", "-", it["nice"].lower()).strip("-")
            )
            try:
                group.append(
                    st.Page(
                        page=it["app_file"],
                        title=it["title"],
                        # icon="📄",
                        url_path=url_path,
                    )
                )
            except TypeError:
                group.append(st.Page(page=it["app_file"], title=it["title"], icon="📄"))
        if group:
            pages[phase] = group

    if len(pages) == 1:
        st.sidebar.warning("Keine Treffer – Filter anpassen.")
        pages["Ergebnis"] = [
            st.Page(
                page=lambda: st.info("Keine Projekte gefunden."),
                title="Keine Treffer",
                icon="❔",
            )
        ]

    nav = st.navigation(pages, position="sidebar", expanded=True)
    nav.run()
