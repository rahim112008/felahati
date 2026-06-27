import sqlalchemy as db
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy import Column, Integer, String, Float, Text, DateTime, Boolean
from datetime import datetime
import bcrypt

Base = declarative_base()
engine = db.create_engine('sqlite:///agriplateforme.db', echo=True)
Session = sessionmaker(bind=engine)

# --- MODÈLES ---
class Utilisateur(Base):
    __tablename__ = 'utilisateurs'
    id = Column(Integer, primary_key=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(128), nullable=False)
    role = Column(String(20), default='agriculteur')  # agriculteur, transporteur, acheteur, admin
    telephone = Column(String(20))
    localisation = Column(String(200))
    date_inscription = Column(DateTime, default=datetime.now)
    actif = Column(Boolean, default=True)

    def set_password(self, password):
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password_hash.encode('utf-8'))

class Annonce(Base):
    __tablename__ = 'annonces'
    id = Column(Integer, primary_key=True)
    utilisateur_id = Column(Integer, nullable=False)
    categorie = Column(String(50))  # recolte, betail, sous-produit, materiel
    titre = Column(String(200), nullable=False)
    description = Column(Text)
    quantite = Column(Float)
    unite = Column(String(20))  # kg, tonne, litre, piece
    prix_unitaire = Column(Float)
    devise = Column(String(10), default='€')
    localisation = Column(String(200))
    image_path = Column(String(500))
    date_creation = Column(DateTime, default=datetime.now)
    date_expiration = Column(DateTime)
    statut = Column(String(20), default='active')  # active, vendue, expiree

class Transaction(Base):
    __tablename__ = 'transactions'
    id = Column(Integer, primary_key=True)
    annonce_id = Column(Integer, nullable=False)
    acheteur_id = Column(Integer, nullable=False)
    vendeur_id = Column(Integer, nullable=False)
    montant = Column(Float)
    statut = Column(String(20), default='en_attente')  # en_attente, payee, livree, terminee
    date_creation = Column(DateTime, default=datetime.now)

# --- FONCTIONS CRUD ---
def init_db():
    Base.metadata.create_all(engine)
    # Créer un admin par défaut si la base est vide
    session = Session()
    if not session.query(Utilisateur).filter_by(username='admin').first():
        admin = Utilisateur(username='admin', email='admin@agri.com', role='admin')
        admin.set_password('admin123')
        session.add(admin)
        session.commit()
    session.close()

def get_user_by_username(username):
    session = Session()
    user = session.query(Utilisateur).filter_by(username=username).first()
    session.close()
    return user

def create_user(username, email, password, role='agriculteur', telephone='', localisation=''):
    session = Session()
    if get_user_by_username(username):
        session.close()
        return None, "Nom d'utilisateur déjà pris"
    user = Utilisateur(username=username, email=email, role=role, telephone=telephone, localisation=localisation)
    user.set_password(password)
    session.add(user)
    session.commit()
    session.close()
    return user, "Inscription réussie"

def create_annonce(utilisateur_id, categorie, titre, description, quantite, unite, prix_unitaire, localisation, image_path=None):
    session = Session()
    annonce = Annonce(
        utilisateur_id=utilisateur_id,
        categorie=categorie,
        titre=titre,
        description=description,
        quantite=quantite,
        unite=unite,
        prix_unitaire=prix_unitaire,
        localisation=localisation,
        image_path=image_path
    )
    session.add(annonce)
    session.commit()
    session.close()
    return annonce

def get_annonces(categorie=None, statut='active'):
    session = Session()
    query = session.query(Annonce).filter_by(statut=statut)
    if categorie:
        query = query.filter_by(categorie=categorie)
    results = query.order_by(Annonce.date_creation.desc()).all()
    session.close()
    return results

def get_annonce_by_id(annonce_id):
    session = Session()
    annonce = session.query(Annonce).filter_by(id=annonce_id).first()
    session.close()
    return annonce

def update_annonce_statut(annonce_id, nouveau_statut):
    session = Session()
    annonce = session.query(Annonce).filter_by(id=annonce_id).first()
    if annonce:
        annonce.statut = nouveau_statut
        session.commit()
    session.close()

def get_utilisateur_by_id(user_id):
    session = Session()
    user = session.query(Utilisateur).filter_by(id=user_id).first()
    session.close()
    return user