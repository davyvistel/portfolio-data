import streamlit as st

st.set_page_config(
    page_title="Davy Vistel — Portfolio Data Analyst",
    layout="wide"
)

st.markdown("""
<style>
.stApp { background-color: #0a0a0a; color: #ffffff; }
[data-testid="stSidebar"] { background-color: #111111; border-right: 1px solid #222222; }
[data-testid="stSidebar"] * { color: #a0a0a0 !important; }
[data-testid="stSidebarNav"] { display: none; }
.hero { background: #111111; border: 1px solid #222222; border-radius: 12px; padding: 48px 40px; margin-bottom: 32px; text-align: center; }
.hero h1 { font-size: 2.6rem; font-weight: 800; color: #ffffff; margin-bottom: 8px; }
.hero .sub { font-size: 1rem; color: #a0a0a0; margin-bottom: 20px; }
.badge { display: inline-block; background: #1a1a1a; color: #00d4aa; border: 1px solid #00d4aa; padding: 4px 14px; border-radius: 20px; font-size: 0.8rem; margin: 3px; }
.kpi-card { background: #111111; border: 1px solid #222222; border-top: 3px solid #00d4aa; border-radius: 10px; padding: 24px 20px; text-align: center; margin-bottom: 16px; }
.kpi-value { font-size: 2rem; font-weight: 800; color: #00d4aa; }
.kpi-label { font-size: 0.82rem; color: #a0a0a0; margin-top: 6px; }
.prob-card { border-radius: 8px; padding: 16px 20px; margin-bottom: 12px; background: #111111; border: 1px solid #222222; }
.prob-rouge { border-left: 3px solid #ff4d4d; }
.prob-orange { border-left: 3px solid #ffaa00; }
.prob-vert { border-left: 3px solid #00d4aa; }
.prob-card .titre { color: #ffffff; font-weight: 600; font-size: 0.95rem; margin-bottom: 4px; }
.prob-card .desc { color: #a0a0a0; font-size: 0.85rem; margin: 0; }
.section-title { font-size: 1rem; font-weight: 700; color: #00d4aa; text-transform: uppercase; letter-spacing: 1px; border-bottom: 1px solid #222222; padding-bottom: 8px; margin-bottom: 20px; margin-top: 10px; }
.info-block { background: #111111; border: 1px solid #222222; border-radius: 8px; padding: 20px; }
.info-block p { color: #a0a0a0; font-size: 0.88rem; margin: 6px 0; }
.info-block span { color: #ffffff; }
#MainMenu {visibility: hidden;} footer {visibility: hidden;}

/* Fix filtre multiselect fond blanc */
[data-baseweb="select"] { background-color: #1a1a1a !important; }
[data-baseweb="select"] * { background-color: #1a1a1a !important; color: #ffffff !important; }
[data-baseweb="tag"] { background-color: #00d4aa !important; color: #000000 !important; }
[data-baseweb="popover"] { background-color: #1a1a1a !important; }
div[data-testid="stMultiSelect"] div { background-color: #1a1a1a !important; color: #ffffff !important; }
</style>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("## Davy Vistel")
    st.markdown("<span style='color:#00d4aa;font-size:0.85rem;'>Data Analyst</span>", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("Période : **2023**")
    st.markdown("École : **Guardia Online**")
    st.markdown("---")
    st.markdown("**Pages**")
    st.page_link("app.py", label="Accueil")
    st.page_link("pages/1_Conversion_Mobile.py", label="Conversion Mobile")
    st.page_link("pages/2_Litiges.py", label="Litiges & Retards")
    st.page_link("pages/3_Marketing.py", label="Marketing")
    st.page_link("pages/4_Clients.py", label="Clients & Satisfaction")
    st.markdown("---")
    st.markdown("""
<a href="https://github.com/davyvistel/portfolio-data" target="_blank" style="display:flex; align-items:center; gap:8px; text-decoration:none; color:#a0a0a0; font-size:0.85rem;">
    <svg height="18" width="18" viewBox="0 0 16 16" fill="#a0a0a0">
        <path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 
        0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52
        -.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2
        -3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82
        .64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 
        2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 
        1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/>
    </svg>
    davyvistel
</a>
""", unsafe_allow_html=True)
    st.caption("Données pédagogiques — Guardia Online")

# HERO
st.markdown("""
<div class="hero">
  <h1>Davy Vistel — Portfolio Data Analyst</h1>
  <div class="sub">Projet fil rouge · CardiaCollect · Nettoyage · Analyse · Visualisation</div>
  <div>
    <span class="badge">Python</span>
    <span class="badge">Pandas</span>
    <span class="badge">Power BI</span>
    <span class="badge">DAX</span>
    <span class="badge">Streamlit</span>
    <span class="badge">Plotly</span>
  </div>
</div>
""", unsafe_allow_html=True)

# KPIs
st.markdown('<div class="section-title">Chiffres clés 2023</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown('<div class="kpi-card"><div class="kpi-value">499 078 €</div><div class="kpi-label">CA Total</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="kpi-card"><div class="kpi-value">1 845</div><div class="kpi-label">Clients actifs</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="kpi-card"><div class="kpi-value">99,82 €</div><div class="kpi-label">Panier moyen</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="kpi-card"><div class="kpi-value">51,8 %</div><div class="kpi-label">Sessions mobile</div></div>', unsafe_allow_html=True)

# PROBLEMATIQUES
st.markdown('<div class="section-title">Problématiques analysées</div>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="prob-card prob-rouge">
      <div class="titre">Conversion mobile</div>
      <p class="desc">0,6 % vs 1,9 % desktop — 3x moins performant</p>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="prob-card prob-orange">
      <div class="titre">Litiges en hausse</div>
      <p class="desc">300 litiges — +35 % tickets retard en décembre</p>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="prob-card prob-vert">
      <div class="titre">Budget non piloté</div>
      <p class="desc">769 457 € investis — ROAS incalculable</p>
    </div>""", unsafe_allow_html=True)

# CONTEXTE
st.markdown('<div class="section-title">Contexte entreprise</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.markdown("""
    <div class="info-block">
      <p>Secteur <span>Vente en ligne cartes à collectionner</span></p>
      <p>Localisation <span>Lyon, France</span></p>
      <p>Effectif <span>84 collaborateurs</span></p>
      <p>CA <span>8,2 M€ — Croissance +18 %</span></p>
      <p>Commandes <span>120 000 annuelles</span></p>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="info-block">
      <p>Produits <span>Pokémon / Magic / Yu-Gi-Oh</span></p>
      <p>Modèle <span>Marketplace B2C — commissions 7-12 %</span></p>
      <p>Livraison <span>Colissimo + Mondial Relay</span></p>
      <p>Outils <span>HubSpot / Odoo / Zendesk / Power BI</span></p>
      <p>Fondée <span>2017 — par deux frères</span></p>
    </div>""", unsafe_allow_html=True)