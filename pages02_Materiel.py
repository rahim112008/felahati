import streamlit as st
from database import create_annonce, get_annonces

def show():
    st.title("🚜 Matériel Agricole")
    
    # --- DÉPÔT D'ANNONCE MATÉRIEL ---
    with st.expander("➕ Mettre en vente ou en location du matériel"):
        with st.form("depot_materiel"):
            col1, col2 = st.columns(2)
            with col1:
                titre = st.text_input("Matériel (ex: Tracteur John Deere 6150R)")
                description = st.text_area("Description (année, heures, état, etc.)")
                type_offre = st.selectbox("Type d'offre", ["Vente", "Location"])
            with col2:
                prix = st.number_input("Prix (€)", min_value=0.0, step=1.0)
                if type_offre == "Location":
                    prix_location = st.number_input("Prix par jour (€)", min_value=0.0, step=1.0)
                localisation = st.text_input("Localisation")
            image = st.file_uploader("Photo du matériel", type=["jpg", "jpeg", "png"])
            submitted = st.form_submit_button("Publier")
            
            if submitted and titre:
                annonce = create_annonce(
                    st.session_state.user_id,
                    "materiel",
                    f"{type_offre} - {titre}",
                    description,
                    1, "piece",
                    prix,
                    localisation,
                    None
                )
                st.success("✅ Annonce publiée !")
                st.rerun()
    
    # --- AFFICHAGE DES ANNONCES MATÉRIEL ---
    st.subheader("🔧 Annonces de matériel")
    annonces = get_annonces(categorie="materiel")
    
    if not annonces:
        st.info("Aucun matériel disponible.")
        return
    
    for annonce in annonces:
        with st.container():
            col1, col2 = st.columns([1, 4])
            with col1:
                st.image("https://via.placeholder.com/120x120?text=Tracteur", width=120)
            with col2:
                st.subheader(annonce.titre)
                st.write(f"💰 {annonce.prix_unitaire}€")
                st.write(f"📍 {annonce.localisation}")
                st.write(annonce.description[:200])
                if st.button("📞 Contacter le vendeur", key=f"contact_materiel_{annonce.id}"):
                    st.info("Messagerie en développement.")
            st.divider()