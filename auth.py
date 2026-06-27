import streamlit as st
from database import get_user_by_username, create_user

def init_session_state():
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'username' not in st.session_state:
        st.session_state.username = None
    if 'user_id' not in st.session_state:
        st.session_state.user_id = None
    if 'role' not in st.session_state:
        st.session_state.role = None

def login(username, password):
    user = get_user_by_username(username)
    if user and user.check_password(password) and user.actif:
        st.session_state.authenticated = True
        st.session_state.username = user.username
        st.session_state.user_id = user.id
        st.session_state.role = user.role
        return True
    return False

def logout():
    st.session_state.authenticated = False
    st.session_state.username = None
    st.session_state.user_id = None
    st.session_state.role = None
    st.rerun()

def afficher_login():
    st.sidebar.title("🔐 Connexion")
    with st.sidebar.form("login_form"):
        username = st.text_input("Nom d'utilisateur")
        password = st.text_input("Mot de passe", type="password")
        submitted = st.form_submit_button("Se connecter")
        if submitted:
            if login(username, password):
                st.success("✅ Connecté !")
                st.rerun()
            else:
                st.error("❌ Identifiants invalides")
    
    with st.sidebar.expander("🆕 Créer un compte"):
        with st.form("register_form"):
            new_username = st.text_input("Choisissez un nom")
            new_email = st.text_input("Email")
            new_password = st.text_input("Mot de passe", type="password")
            role = st.selectbox("Je suis", ["agriculteur", "transporteur", "acheteur", "éleveur"])
            submitted_reg = st.form_submit_button("S'inscrire")
            if submitted_reg:
                user, msg = create_user(new_username, new_email, new_password, role)
                if user:
                    st.success("✅ Compte créé ! Connectez-vous.")
                else:
                    st.error(f"❌ {msg}")

def afficher_info_utilisateur():
    if st.session_state.authenticated:
        st.sidebar.write(f"👤 **{st.session_state.username}**")
        st.sidebar.write(f"🎯 Rôle : {st.session_state.role}")
        if st.sidebar.button("🚪 Déconnexion"):
            logout()