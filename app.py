import streamlit as st
from database import init_db
from auth import init_session_state, afficher_login, afficher_info_utilisateur, logout

# --- INITIALISATION ---
init_db()
init_session_state()

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="AgriPlateforme - Écosystème Agricole",
    page_icon="🌾",
    layout="wide"
)

# --- SIDEBAR : AUTHENTIFICATION ---
if not st.session_state.authenticated:
    afficher_login()
    st.warning("🔒 Veuillez vous connecter pour accéder à la plateforme.")
    st.stop()

# --- UTILISATEUR CONNECTÉ : AFFICHAGE DES INFOS ---
afficher_info_utilisateur()

# --- NAVIGATION PRINCIPALE ---
st.sidebar.title("📋 Navigation")
page = st.sidebar.radio(
    "Aller à",
    ["🏪 Marché", "🚜 Matériel", "🚛 Transport", "📊 Conseil IA", "👤 Mon Profil"]
)

# --- ROUTAGE VERS LES PAGES ---
if page == "🏪 Marché":
    from pages import 01_Marche as marche
    marche.show()
elif page == "🚜 Matériel":
    from pages import 02_Materiel as materiel
    materiel.show()
elif page == "🚛 Transport":
    from pages import 03_Transport as transport
    transport.show()
elif page == "📊 Conseil IA":
    from pages import 04_IA_Conseil as ia
    ia.show()
elif page == "👤 Mon Profil":
    from pages import 05_Profil as profil
    profil.show()