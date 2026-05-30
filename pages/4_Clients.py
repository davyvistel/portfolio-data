import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Clients & Satisfaction", layout="wide")

st.markdown("""
<style>
    .stApp { background-color: #0a0a0a; color: #ffffff; }
    [data-testid="stSidebar"] { background-color: #111111; border-right: 1px solid #222222; }
    [data-testid="stSidebar"] * { color: #a0a0a0 !important; }
    [data-testid="stSidebarNav"] { display: none; }
    .kpi-card { background: #111111; border: 1px solid #222222; border-top: 3px solid #00d4aa; border-radius: 10px; padding: 24px 20px; text-align: center; margin-bottom: 16px; }
    .kpi-value { font-size: 2rem; font-weight: 800; color: #00d4aa; }
    .kpi-label { font-size: 0.82rem; color: #a0a0a0; margin-top: 6px; }
    .section-title { font-size: 1rem; font-weight: 700; color: #00d4aa; text-transform: uppercase; letter-spacing: 1px; border-bottom: 1px solid #222222; padding-bottom: 8px; margin-bottom: 20px; margin-top: 10px; }
    .insight-card { background: #111111; border: 1px solid #222222; border-left: 3px solid #00d4aa; border-radius: 8px; padding: 14px 18px; margin-top: 10px; }
    .insight-card p { color: #a0a0a0; margin: 0; font-size: 0.88rem; }
    .conclusion { background: #111111; border: 1px solid #222222; border-left: 3px solid #00d4aa; border-radius: 8px; padding: 20px; }
    .conclusion p { color: #a0a0a0; margin: 0; font-size: 0.9rem; line-height: 1.7; }
    .conclusion strong { color: #ffffff; }
    #MainMenu {visibility: hidden;} footer {visibility: hidden;}

    /* Fix multiselect fond blanc */
    [data-baseweb="select"] > div { background-color: #1a1a1a !important; border-color: #333333 !important; }
    [data-baseweb="select"] span { color: #ffffff !important; }
    [data-baseweb="tag"] { background-color: #00d4aa !important; }
    [data-baseweb="tag"] span { color: #000000 !important; }
    [data-baseweb="tag"] button span { color: #000000 !important; }
    [data-baseweb="popover"] ul { background-color: #1a1a1a !important; }
    [data-baseweb="popover"] li { background-color: #1a1a1a !important; color: #ffffff !important; }
    [data-baseweb="popover"] li:hover { background-color: #00d4aa22 !important; }
    [data-testid="stMultiSelect"] label { color: #a0a0a0 !important; }
</style>
""", unsafe_allow_html=True)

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

@st.cache_data
def load_data():
    base = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    transactions = pd.read_csv(os.path.join(base, "fait_transactions.csv"))
    feedback = pd.read_csv(os.path.join(base, "dim_feedback.csv"))
    produits = pd.read_csv(os.path.join(base, "dim_produits.csv"))
    return transactions, feedback, produits

transactions_df, feedback_df, produits_df = load_data()

transactions_df["date_commande"] = pd.to_datetime(transactions_df["date_commande"])
transactions_df["mois"] = transactions_df["date_commande"].dt.strftime("%b")
transactions_df["mois_num"] = transactions_df["date_commande"].dt.month

transactions_prod = transactions_df.merge(produits_df[["id_produit", "categorie"]], on="id_produit", how="left")

ca_total = round(transactions_df["montant"].sum(), 2)
panier_moyen = round(transactions_df["montant"].mean(), 2)
clients_actifs = transactions_df["id_client"].nunique()
feedbacks_negatifs = len(feedback_df[feedback_df["avis"].isin(["Pas clair", "Trop lent"])])

panier_ville = transactions_df.groupby("ville")["montant"].mean().reset_index()
panier_ville.columns = ["Ville", "Panier moyen (€)"]
panier_ville["Panier moyen (€)"] = panier_ville["Panier moyen (€)"].round(2)
panier_ville = panier_ville.dropna().sort_values("Panier moyen (€)", ascending=False).head(5)

commandes_mois = transactions_df.groupby(["mois", "mois_num"]).size().reset_index(name="Commandes")
commandes_mois = commandes_mois.sort_values("mois_num")

ca_categorie = transactions_prod.groupby("categorie")["montant"].sum().reset_index()
ca_categorie.columns = ["Catégorie", "CA (€)"]
ca_categorie["CA (€)"] = ca_categorie["CA (€)"].round(0)
ca_categorie = ca_categorie.sort_values("CA (€)", ascending=False)

feedbacks_count = feedback_df.groupby("avis").size().reset_index(name="Nombre")

couleurs_avis = {
    "Excellent": "#00d4aa",
    "Super service": "#1a4a3a",
    "Pas clair": "#ff4d4d",
    "Trop lent": "#ffaa00"
}
feedbacks_count["couleur"] = feedbacks_count["avis"].map(couleurs_avis)

st.markdown('<div class="section-title">Clients & Satisfaction — Analyse 2023</div>', unsafe_allow_html=True)
st.markdown("<span style='color:#a0a0a0; font-size:0.9rem;'>Audience : Marketing + Direction &nbsp;·&nbsp; Période : 01/01/2023 – 31/12/2023</span>", unsafe_allow_html=True)
st.divider()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{ca_total:,.0f} €</div><div class="kpi-label">CA Total</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{clients_actifs}</div><div class="kpi-label">Clients actifs</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{panier_moyen} €</div><div class="kpi-label">Panier moyen</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{feedbacks_negatifs}</div><div class="kpi-label">Feedbacks négatifs</div></div>', unsafe_allow_html=True)

st.divider()

villes_dispo = panier_ville["Ville"].tolist()
villes_selec = st.multiselect("Filtrer par ville", villes_dispo, default=villes_dispo)
panier_filtre = panier_ville[panier_ville["Ville"].isin(villes_selec)]

col1, col2 = st.columns(2)
with col1:
    st.markdown('<div class="section-title">Panier moyen par ville</div>', unsafe_allow_html=True)
    fig1 = px.bar(panier_filtre, x="Ville", y="Panier moyen (€)", color="Ville",
        color_discrete_sequence=["#00d4aa", "#1a4a3a", "#0d2e25", "#00a882", "#006b52"],
        text="Panier moyen (€)")
    fig1.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", showlegend=False,
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        bargap=0.6)
    fig1.update_traces(textfont_color="#ffffff")
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown("""
    <div class="insight-card">
        <p>Panier moyen homogène entre les villes — pas de disparité géographique significative.</p>
    </div>""", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="section-title">Évolution mensuelle des commandes</div>', unsafe_allow_html=True)
    fig2 = px.line(commandes_mois, x="mois", y="Commandes",
        color_discrete_sequence=["#00d4aa"], markers=True)
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0",
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"))
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown("""
    <div class="insight-card">
        <p>Pic en décembre — forte saisonnalité Noël et sorties d'extensions.</p>
    </div>""", unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    st.markdown('<div class="section-title">CA par catégorie produit</div>', unsafe_allow_html=True)
    fig3 = px.bar(ca_categorie, x="Catégorie", y="CA (€)", color="Catégorie",
        color_discrete_sequence=["#00d4aa", "#1a4a3a", "#0d2e25"], text="CA (€)")
    fig3.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", showlegend=False,
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        bargap=0.6)
    fig3.update_traces(textfont_color="#ffffff")
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown("""
    <div class="insight-card">
        <p>Yu-Gi-Oh et Pokémon dominent le CA — concentrer les campagnes sur ces deux catégories.</p>
    </div>""", unsafe_allow_html=True)

with col4:
    st.markdown('<div class="section-title">Feedbacks clients</div>', unsafe_allow_html=True)
    fig4 = px.bar(feedbacks_count, x="avis", y="Nombre",
        color="avis",
        color_discrete_map=couleurs_avis,
        text="Nombre")
    fig4.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", showlegend=False,
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        bargap=0.6)
    fig4.update_traces(textfont_color="#ffffff")
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown(f"""
    <div class="insight-card">
        <p>{feedbacks_negatifs} feedbacks négatifs — confirment les problèmes d'expérience mobile.</p>
    </div>""", unsafe_allow_html=True)

st.divider()
st.markdown('<div class="section-title">Conclusion & Recommandation</div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="conclusion">
    <p>
        <strong>Résultats clés :</strong> CA total {ca_total:,.0f} € dominé par Yu-Gi-Oh et Pokémon.
        Panier moyen homogène entre les villes. {feedbacks_negatifs} feedbacks négatifs confirment
        les problèmes d'expérience mobile.<br><br>
        <strong>Recommandation (2 à 3 mois) :</strong> Concentrer les campagnes sur Yu-Gi-Oh et Pokémon mobile.
        Croiser les feedbacks "Trop lent" avec les logs pour identifier les pages lentes.
        Responsable : <strong>Marketing + Direction</strong>.
    </p>
</div>
""", unsafe_allow_html=True)