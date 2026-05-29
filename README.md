# CardiaCollect — Dashboard Data Analyst 2023

Dashboard interactif développé dans le cadre d'un projet Data Analyst (Guardia Online).

## Contexte
CardiaCollect est une PME lyonnaise spécialisée dans la vente en ligne de cartes à collectionner (Pokémon, Magic, Yu-Gi-Oh). Ce dashboard analyse les données 2023 autour de 3 problématiques :
- Taux de conversion mobile 0,6 % vs 1,9 % desktop
- 300 litiges en hausse depuis décembre 2023
- Budget marketing 769 457 € sans ROAS calculable

## Stack technique
- Python 3.14
- Streamlit
- Pandas
- Plotly

## Pages
- **Accueil** — contexte et chiffres clés
- **Conversion Mobile** — analyse comportement mobile vs desktop
- **Litiges & Retards** — types, tendances, statuts
- **Marketing** — CTR, CPC, CPM par canal
- **Clients & Satisfaction** — CA, panier moyen, feedbacks

## Lancer en local
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Données
Données pédagogiques générées pour la formation Guardia Online. 

## Auteur
Davy Vistel — Data Analyst | Guardia Online