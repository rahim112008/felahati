import streamlit as st
from database import get_utilisateur_by_id

def show():
    st.title("🚛 Logistique & Transport")
    
    st.info("""
    📍 **Module de mise en relation transporteur**
    
    - **Transporteurs disponibles** : activez votre statut "Disponible"
    - **Demandes de transport** : publiez un chargement à transporter
    """)
    
    # --- SIMULATION DE DISPONIBILITÉ ---
    with st.expander("🚚 Je suis transporteur - Gérer ma disponibilité"):
        disponible = st.toggle("🟢 Disponible pour transporter")
        if disponible:
            st.success("Vous êtes maintenant visible par les agriculteurs.")
            # En production, mettre à jour le statut dans la base
        else:
            st.info("Vous n'êtes pas disponible.")
    
    # --- DEMANDE DE TRANSPORT ---
    with st.expander("📦 Je cherche un transporteur"):
        with st.form("demande_transport"):
            col1, col2 = st.columns(2)
            with col1:
                origine = st.text_input("Lieu de chargement")
                date = st.date_input("Date souhaitée")
            with col2:
                destination = st.text_input("Lieu de livraison")
                poids = st.number_input("Poids (tonnes)", min_value=0.1, step=0.1)
            submitted = st.form_submit_button("Publier la demande")
            if submitted and origine and destination:
                st.success("✅ Demande publiée ! Des transporteurs vont vous contacter.")
    
    # --- TRANSPORTEURS DISPONIBLES (SIMULATION) ---
    st.subheader("🚛 Transporteurs disponibles à proximité")
    
    transporteurs = [
        {"nom": "SARL Dupont Transport", "localisation": "Rennes", "capacite": "5T", "tarif": "2.50€/km"},
        {"nom": "Leblanc Logistique", "localisation": "Nantes", "capacite": "12T", "tarif": "2.20€/km"},
        {"nom": "Transports Bretagne", "localisation": "Vannes", "capacite": "8T", "tarif": "2.80€/km"},
    ]
    
    for t in transporteurs:
        with st.container():
            col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
            col1.write(f"**{t['nom']}**")
            col2.write(f"📍 {t['localisation']}")
            col3.write(f"📦 {t['capacite']}")
            col4.write(f"💰 {t['tarif']}")
            if col4.button("📞 Contacter", key=f"trans_{t['nom']}"):
                st.info("Messagerie en développement.")
        st.divider()