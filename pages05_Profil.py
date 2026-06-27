import streamlit as st
from database import get_utilisateur_by_id, get_annonces

def show():
    st.title("👤 Mon Profil")
    
    user = get_utilisateur_by_id(st.session_state.user_id)
    if not user:
        st.error("Utilisateur non trouvé.")
        return
    
    col1, col2 = st.columns([1, 2])
    with col1:
        st.image("https://via.placeholder.com/150x150?text=👨‍🌾", width=150)
    
    with col2:
        st.subheader(f"@{user.username}")
        st.write(f"📧 {user.email}")
        st.write(f"🎯 Rôle : {user.role}")
        st.write(f"📍 {user.localisation or 'Non renseigné'}")
        st.write(f"📅 Membre depuis le {user.date_inscription.strftime('%d/%m/%Y')}")
    
    # --- MES ANNONCES ---
    st.subheader("📋 Mes annonces")
    annonces = get_annonces()
    mes_annonces = [a for a in annonces if a.utilisateur_id == st.session_state.user_id]
    
    if not mes_annonces:
        st.info("Vous n'avez pas encore d'annonces.")
    else:
        for annonce in mes_annonces:
            col1, col2 = st.columns([3, 1])
            with col1:
                st.write(f"**{annonce.titre}** - {annonce.quantite} {annonce.unite}")
                st.caption(f"Statut : {annonce.statut}")
            with col2:
                if st.button("❌ Supprimer", key=f"del_{annonce.id}"):
                    # En production, implémenter la suppression
                    st.warning("Fonctionnalité de suppression à venir.")
            st.divider()