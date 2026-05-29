import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(page_title="Conversion Mobile",  layout="wide")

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
    .conclusion { background: #111111; border: 1px solid #222222; border-left: 3px solid #ff4d4d; border-radius: 8px; padding: 20px; }
    .conclusion p { color: #a0a0a0; margin: 0; font-size: 0.9rem; line-height: 1.7; }
    .conclusion strong { color: #ffffff; }
    #MainMenu {visibility: hidden;} footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# SIDEBAR
with st.sidebar:
    st.markdown("### CardiaCollect")
    st.markdown("---")
    st.markdown("Analyste : **Davy Vistel**")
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
    st.caption("Données pédagogiques — Guardia Online")

# CHARGEMENT
@st.cache_data
def load_data():
    base = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
    sessions = pd.read_csv(os.path.join(base, "fait_sessions.csv"))
    return sessions

sessions_df = load_data()

# CALCULS
sessions_count = sessions_df.groupby("device").agg(
    Sessions=("id_session", "count"),
    Duree=("duree", "mean"),
    Pages=("page_vues", "mean")
).reset_index()
sessions_count.columns = ["Device", "Sessions", "Durée moyenne (s)", "Pages vues moy."]
sessions_count["Durée moyenne (s)"] = sessions_count["Durée moyenne (s)"].round(0).astype(int)
sessions_count["Pages vues moy."] = sessions_count["Pages vues moy."].round(0).astype(int)
sessions_count["Device"] = sessions_count["Device"].str.capitalize()

total = sessions_count["Sessions"].sum()
mobile_row = sessions_count[sessions_count["Device"] == "Mobile"]
mobile_pct = round(mobile_row["Sessions"].values[0] / total * 100, 1) if len(mobile_row) > 0 else 51.8
mobile_duree = mobile_row["Durée moyenne (s)"].values[0] if len(mobile_row) > 0 else 301
mobile_pages = mobile_row["Pages vues moy."].values[0] if len(mobile_row) > 0 else 10

funnel = pd.DataFrame({
    "Étape": ["view", "add_to_cart", "click"],
    "Nombre": [137, 134, 129]
})

# TITRE
st.markdown('<div class="section-title">Conversion Mobile — Analyse comportement</div>', unsafe_allow_html=True)
st.markdown("<span style='color:#a0a0a0; font-size:0.9rem;'>Audience : Produit + IT &nbsp;·&nbsp; Période : 01/01/2023 – 31/12/2023</span>", unsafe_allow_html=True)

st.divider()

# KPIs
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{mobile_pct} %</div><div class="kpi-label">Sessions mobile</div></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{mobile_duree} s</div><div class="kpi-label">Durée moy. mobile</div></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="kpi-card"><div class="kpi-value">{mobile_pages}</div><div class="kpi-label">Pages vues moy.</div></div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="kpi-card"><div class="kpi-value">0,6 %</div><div class="kpi-label">Conversion mobile (CDC)</div></div>', unsafe_allow_html=True)

st.divider()

# GRAPHIQUES
col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="section-title">Répartition mobile / desktop</div>', unsafe_allow_html=True)
    fig = px.pie(sessions_count, values="Sessions", names="Device",
        color_discrete_sequence=["#00d4aa", "#222222"], hole=0.45)
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", legend=dict(font=dict(color="#a0a0a0")))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown(f"""
    <div class="insight-card">
        <p>{mobile_pct} % du trafic provient du mobile contre {round(100-mobile_pct,1)} % desktop.</p>
    </div>""", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="section-title">Durée moyenne par device</div>', unsafe_allow_html=True)
    fig2 = px.bar(sessions_count, x="Device", y="Durée moyenne (s)",
        color="Device", color_discrete_sequence=["#00d4aa", "#1a4a3a"], text="Durée moyenne (s)")
    fig2.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", showlegend=False,
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"))
    fig2.update_traces(textfont_color="#ffffff")
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown("""
    <div class="insight-card">
        <p>Durée mobile ≈ desktop — le problème n'est pas l'engagement mais l'étape paiement.</p>
    </div>""", unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown('<div class="section-title">Funnel événements web</div>', unsafe_allow_html=True)
    fig3 = px.funnel(funnel, x="Nombre", y="Étape", color_discrete_sequence=["#00d4aa"])
    fig3.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", yaxis=dict(color="#a0a0a0"), xaxis=dict(color="#a0a0a0"))
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown("""
    <div class="insight-card">
        <p>137 view → 134 add_to_cart → 129 click. Très peu d'abandon en navigation.</p>
    </div>""", unsafe_allow_html=True)

with col4:
    st.markdown('<div class="section-title">Pages vues par device</div>', unsafe_allow_html=True)
    fig4 = px.bar(sessions_count, x="Device", y="Pages vues moy.",
        color="Device", color_discrete_sequence=["#00d4aa", "#1a4a3a"], text="Pages vues moy.")
    fig4.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font_color="#a0a0a0", showlegend=False,
        xaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"),
        yaxis=dict(color="#a0a0a0", gridcolor="#1a1a1a"))
    fig4.update_traces(textfont_color="#ffffff")
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown("""
    <div class="insight-card">
        <p>Pages vues identiques mobile et desktop — l'utilisateur mobile explore autant.</p>
    </div>""", unsafe_allow_html=True)

st.divider()
st.markdown('<div class="section-title">Conclusion & Recommandation</div>', unsafe_allow_html=True)
st.markdown("""
<div class="conclusion">
    <p>
        <strong>Problème identifié :</strong> Taux de conversion mobile 0,6 % vs 1,9 % desktop — 3x moins.
        Pourtant engagement identique (durée, pages vues). Le blocage se situe à l'étape paiement.<br><br>
        <strong>Recommandation URGENTE :</strong> Refondre l'expérience de paiement mobile — simplifier le formulaire,
        optimiser la vitesse. Impact estimé : <strong>+1 point de conversion mobile</strong>. Responsable : Produit + IT.
    </p>
</div>
""", unsafe_allow_html=True)