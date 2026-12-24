from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Smart Football Scout", page_icon="⚽", layout="centered")
ROOT = Path(__file__).resolve().parent
st.html(ROOT / "scout.css")

ACTIONS = [
    ("Recherche", "Rechercher un joueur", "Trouver des joueurs selon le poste, l’âge et le budget.",
     '<circle cx="10" cy="10" r="7"/><path d="m15 15 6 6"/>'),
    ("Similaires", "Trouver des joueurs similaires", "Identifier des alternatives à un joueur de référence.",
     '<g fill="currentColor" stroke="none"><circle cx="6" cy="12" r="4"/><circle cx="17" cy="6" r="4"/><circle cx="17" cy="18" r="4"/></g>'),
    ("Evaluation", "Évaluer un nouveau joueur", "Prédire un poste et estimer une valeur FIFA.",
     '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M8 8h8M8 12h8M8 16h4"/>'),
]


def home():
    rows = ""
    for route, title, description, icon in ACTIONS:
        rows += f"""
        <a class="action" href="./{route}" target="_self">
          <span class="badge"><svg viewBox="0 0 24 24" aria-hidden="true">{icon}</svg></span>
          <span><strong>{title}</strong><small>{description}</small></span>
          <span class="arrow" aria-hidden="true">&gt;</span>
        </a>"""
    st.html(f"<h1>Que souhaitez-vous faire ?</h1>{rows}")


def pending():
    st.title(current.title)
    st.info("Ce module est en attente d’intégration.")
    st.page_link(pages[-1], label="Évaluer un nouveau joueur →")


pages = [st.Page(home, title="Accueil", default=True)]
for route, _, _, _ in ACTIONS:
    file = ROOT / "pages" / f"{route}.py"
    ready = file.is_file() and file.read_text(encoding="utf-8-sig").strip()
    pages.append(st.Page(file if ready else pending, url_path=route,
                         title="Évaluation" if route == "Evaluation" else route))

current = st.navigation(pages, position="hidden")
links = "".join(
    f'<a href="./{page.url_path}" target="_self" '
    f'aria-current="{"page" if current.url_path == page.url_path else "false"}">{page.title}</a>'
    for page in pages
)
with st.container(key="scout"):
    st.html(f"""
      <div class="brand"><strong>Smart Football Scout</strong><span>Espace recruteur</span></div>
      <nav class="scout-nav" aria-label="Navigation principale">{links}</nav>
    """)
    with st.container(key="content"):
        current.run()
