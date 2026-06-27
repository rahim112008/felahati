import streamlit as st
import pandas as pd
from database import create_annonce, get_annonces, get_utilisateur_by_id

def show():
    st.title("🏪 Marché Agricole")
    
    # --- DÉPÔT D'ANNONCE ---
    with st.expander("➕ Déposer une annonce"):
        with st.form("depot_annonce"):
            col1, col2 = st.columns(2)
            with col1:
                categorie = st.selectbox("Catégorie", ["recolte", "betail", "sous-produit"])
                titre = st.text_input("Titre de l'annonce")
                description = st.text_area("Description")
            with col2:
                quantite = st.number_input("Quantité", min_value=0.0, step=0.1)
                unite = st.selectbox("Unité", ["kg", "tonne", "litre", "piece", "botte"])
                prix = st.number_input("Prix unitaire (€)", min_value=0.0, step=0.01)
                localisation = st.text_input("Localisation")
            image = st.file_uploader("Photo (optionnel)", type=["jpg", "jpeg", "png"])
            submitted = st.form_submit_button("Publier l'annonce")
            
            if submitted and titre and quantite > 0:
                # Sauvegarde de l'image (simplifiée)
                image_path = None
                if image:
                    image_path = f"uploads/{st.session_state.user_id}_{titre[:10]}.jpg"
                    # En production, sauvegarder l'image ici
                annonce = create_annonce(
                    st.session_state.user_id,
                    categorie, titre, description,
                    quantite, unite, prix,
                    localisation, image_path
                )
                st.success("✅ Annonce publiée avec succès !")
                st.rerun()
            elif submitted:
                st.error("❌ Veuillez remplir tous les champs obligatoires.")
    
    # --- AFFICHAGE DES ANNONCES ---
    st.subheader("📋 Annonces disponibles")
    
    filtre_categorie = st.selectbox("Filtrer par catégorie", ["Toutes", "recolte", "betail", "sous-produit"])
    categorie = None if filtre_categorie == "Toutes" else filtre_categorie
    
    annonces = get_annonces(categorie=categorie)
    
    if not annonces:
        st.info("Aucune annonce disponible pour le moment.")
        return
    
    for annonce in annonces:
        with st.container():
            col1, col2, col3 = st.columns([1, 3, 1])
            with col1:
                st.image("https://via.placeholder.com/150x150?text=Photo", width=150)
            with col2:
                st.subheader(annonce.titre)
                st.write(f"📦 {annonce.quantite} {annonce.unite} - {annonce.prix_unitaire}€/{annonce.unite}")
                st.write(f"📍 {annonce.localisation}")
                st.caption(f"📅 {annonce.date_creation.strftime('%d/%m/%Y')}")
                st.write(annonce.description[:150] + "..." if len(annonce.description) > 150 else annonce.description)
            with col3:
                vendeur = get_utilisateur_by_id(annonce.utilisateur_id)
                st.write(f"👤 {vendeur.username if vendeur else 'Inconnu'}")
                if st.button("💬 Contacter", key=f"contact_{annonce.id}"):
                    st.info("Fonctionnalité de messagerie à venir.")
                if st.button("🛒 Acheter", key=f"buy_{annonce.id}"):
                    st.info("Système de paiement en développement.")
            st.divider()