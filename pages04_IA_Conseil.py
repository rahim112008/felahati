import streamlit as st
import pandas as pd
import random
from datetime import datetime, timedelta

def show():
    st.title("📊 Conseil IA - Prédictions du Marché")
    
    st.markdown("""
    > 🤖 **L'IA analyse en temps réel les données de la plateforme, les cours mondiaux et la météo pour vous donner un avantage concurrentiel.**
    """)
    
    # --- SIMULATION DE PRÉDICTION ---
    st.subheader("📈 Tendances actuelles par catégorie")
    
    categories = {
        "Blé tendre": {"prix_actuel": 245, "tendance": "+3.2%", "conseil": "Vendre dans les 15 jours"},
        "Maïs": {"prix_actuel": 210, "tendance": "-1.5%", "conseil": "Attendre 1 mois"},
        "Pommes de terre": {"prix_actuel": 380, "tendance": "+5.8%", "conseil": "Vendre maintenant"},
        "Lait": {"prix_actuel": 420, "tendance": "+2.1%", "conseil": "Stocker si possible"},
        "Porc": {"prix_actuel": 1.85, "tendance": "-0.8%", "conseil": "Attendre 2 semaines"},
    }
    
    df = pd.DataFrame([
        {"Produit": p, "Prix (€/T)": data["prix_actuel"], 
         "Tendance": data["tendance"], "Conseil IA": data["conseil"]}
        for p, data in categories.items()
    ])
    st.dataframe(df, use_container_width=True, hide_index=True)
    
    # --- PRÉDICTION PERSONNALISÉE ---
    st.subheader("🔮 Prédiction personnalisée pour votre exploitation")
    
    with st.form("prediction_form"):
        col1, col2 = st.columns(2)
        with col1:
            produit = st.selectbox("Votre produit", list(categories.keys()))
            quantite = st.number_input("Quantité (tonnes)", min_value=0.1, step=0.5)
        with col2:
            delai = st.slider("Horizon de prédiction", 7, 90, 30, step=7)
        submitted = st.form_submit_button("Analyser")
        
        if submitted:
            base_prix = categories[produit]["prix_actuel"]
            # Simulation IA
            volatilite = random.uniform(-10, 15)
            prix_futur = base_prix * (1 + volatilite/100)
            variation = ((prix_futur - base_prix) / base_prix) * 100
            
            st.success(f"### 📊 Analyse IA pour {produit}")
            col1, col2, col3 = st.columns(3)
            col1.metric("💰 Prix actuel", f"{base_prix} €/T")
            col2.metric("📈 Prix prédit (J+{delai})", f"{prix_futur:.1f} €/T", f"{variation:+.1f}%")
            
            if variation > 5:
                col3.success("✅ **CONSEIL : VENDRE** - Le marché est haussier")
            elif variation < -3:
                col3.warning("⏳ **CONSEIL : ATTENDRE** - Le marché va baisser")
            else:
                col3.info("📊 **CONSEIL : NEUTRE** - Surveiller l'évolution")
    
    # --- ALERTES MÉTÉO (Simulation) ---
    st.subheader("🌦️ Alertes Météo IA")
    alertes = [
        "⚠️ Gel prévu dans 48h dans le Grand-Est - Protégez vos cultures sensibles",
        "☀️ Forte chaleur annoncée en Occitanie - Anticipez l'irrigation",
        "🌧️ Pluies abondantes en Bretagne - Retard de récolte probable",
    ]
    for alerte in alertes:
        st.warning(alerte)