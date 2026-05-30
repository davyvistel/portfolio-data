import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Litiges & Retards", layout="wide")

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
    .conclusion { background: #111111; border: 1px solid #222222; border-left: 3px solid #ffaa00; border-radius: 8px; padding: 20px; }
    .conclusion p { color: #a0a0a0; margin: 0; font-size: 0.9rem; line-height: 1.7; }
    .conclusion strong { color: #ffffff; }
    #MainMenu {visibility: hidden;} footer {visibility: hidden;}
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
    litiges = pd.read_csv(os.path.join(base, "fait_litiges.csv"))
    return litiges

litiges_df = load_data()
litiges_df["date_ouverture"] = pd.to_datetime(litiges_df["date_ouverture"])
litiges_df["mois"] = litiges_df["date_ouverture"].dt.strftime("%b")
litiges_df["mois_num"] = litiges_df["date_ouverture"].dt.month
litiges_df["jour_semaine"] = litiges_df["date_ouverture"].dt.day_name()

ordre_jours_fr = ["Lundi", "Mardi", "Mercredi", "Jeudi", "Vendredi", "Samedi", "Dimanche"]
jours_fr = {"Monday": "Lundi", "Tuesday": "Mardi", "Wednesday": "Mercredi",
            "Thursday": "Jeudi", "Friday": "Vendredi", "Saturday": "Samedi", "Sunday": "Dimanche"}
litiges_df["jour_fr"] = litiges_df["jour_semaine"].map(jours_fr)

litiges_type = litiges_df.groupby("type").size().reset_index(name="Nombre")
litiges_mois = litiges_df.groupby(["mois", "mois_num"]).size().reset_index(name="Litiges")
litiges_mois = litiges_mois.sort_values("mois_num")
litiges_jour = litiges_df.groupby("jour_fr").size().reset_index(name="Litiges")
litiges_jour["ordre"] = litiges_jour["jour_fr"].map({j: i for i, j in enumerate(ordre_jours_fr)})
litiges_jour = litiges_jour.sort_values("ordre")
litiges_statut = litiges_df[litiges_df["status"] != "unknown"].groupby("status").size().reset_index(name="Nombre")

total_litiges = len(litiges_df)
type_dominant = litiges_df["type"].value_counts().idxmax()
litiges_ouverts = round(len(litiges_df[litiges_df["status"] == "open"]) / total_litiges * 100, 1)
litiges_retard = len(litiges_df[litiges_df["type"] == "retard"])

st.markdown('<div class="section-title">Litiges & Retards — Analyse 2023</div>', unsafe_allow_html=True)
st.markdown("<span style='color:#a0a0a0; font-size:0.9rem;'>Audience : Logistique + Support &nbsp;·&nbsp; Période : 01/01/2023 – 31/12/2023</span>", unsafe_allow_html=True)
st.divider()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{total_litiges}</div><div class="kpi-label">Litiges total</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{type_dominant}</div><div class="kpi-label">Type dominant</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{litiges_ouverts} %</div><div class="kpi-label">Litiges ouverts</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{litiges_retard}</div><div class="kpi-label">Litiges retard</div></div>', unsafe_allow_html=True)

st.divider()

col1, col2 = st.columns(2)
with col1:
    st.markdown('<div class="section-title">Litiges par type</div>', unsafe_allow_html=True)
    fig1 = px.bar(litiges_type, x="type", y="Nombre", color="type",
        color_discrete_sequence=["#00d4aa", "#1a4a3a", "#0d2e25"], text="Nombre")
    fig1.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", showlegend=False,
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        bargap=0.6)
    fig1.update_traces(textfont_color="#ffffff")
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown(f"""
    <div class="insight-card">
        <p>{type_dominant} est le type dominant — pointe vers un problème d'emballage à l'entrepôt.</p>
    </div>""", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="section-title">Évolution mensuelle des litiges</div>', unsafe_allow_html=True)
    fig2 = px.line(litiges_mois, x="mois", y="Litiges",
        color_discrete_sequence=["#00d4aa"], markers=True)
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0",
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"))
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown("""
    <div class="insight-card">
        <p>Hausse progressive en fin d'année — corrélée à la saisonnalité Noël et sorties d'extensions.</p>
    </div>""", unsafe_allow_html=True)

col3, col4 = st.columns(2)
with col3:
    st.markdown('<div class="section-title">Litiges par jour de semaine</div>', unsafe_allow_html=True)
    fig3 = px.bar(litiges_jour, x="jour_fr", y="Litiges",
        color="Litiges", color_continuous_scale=["#0d2e25", "#00d4aa"], text="Litiges")
    fig3.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", showlegend=False, coloraxis_showscale=False,
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        bargap=0.4)
    fig3.update_traces(textfont_color="#ffffff")
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown("""
    <div class="insight-card">
        <p>Vendredi concentre le plus de litiges — commandes fin de semaine expédiées avec délai.</p>
    </div>""", unsafe_allow_html=True)

with col4:
    st.markdown('<div class="section-title">Litiges par statut</div>', unsafe_allow_html=True)
    fig4 = px.bar(litiges_statut, x="status", y="Nombre", color="status",
        color_discrete_sequence=["#00d4aa", "#ffaa00", "#1a4a3a"], text="Nombre")
    fig4.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", showlegend=False,
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        bargap=0.6)
    fig4.update_traces(textfont_color="#ffffff")
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown(f"""
    <div class="insight-card">
        <p>{litiges_ouverts} % de litiges encore ouverts — charge support importante et risque de perte client.</p>
    </div>""", unsafe_allow_html=True)

st.divider()
st.markdown('<div class="section-title">Conclusion & Recommandation</div>', unsafe_allow_html=True)
st.markdown(f"""
<div class="conclusion">
    <p>
        <strong>Problème identifié :</strong> {total_litiges} litiges en 2023 avec hausse en fin d'année.
        Type dominant : {type_dominant} — problème d'emballage.
        {litiges_retard} retards concentrés via Mondial Relay selon l'équipe logistique.<br><br>
        <strong>Recommandation (1 à 3 mois) :</strong> Améliorer l'emballage et revoir les conditions
        avec Mondial Relay. Impact estimé : <strong>-20 % de litiges</strong>. Responsable : Logistique + Support.
    </p>
</div>
""", unsafe_allow_html=True)