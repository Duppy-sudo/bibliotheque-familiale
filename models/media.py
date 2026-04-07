from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base
import enum

class MediaType(str, enum.Enum):
    LIVRE = "livre"
    BD = "bd"
    CD = "cd"

class Media(Base):
    __tablename__ = "medias"
    
    id = Column(Integer, primary_key=True, index=True)
    type_media = Column(Enum(MediaType), nullable=False)
    titre = Column(String(200), nullable=False)
    isbn_ean = Column(String(13), index=True, nullable=True)
    auteur_artiste = Column(String(200))
    editeur_label = Column(String(100))
    annee = Column(Integer)
    proprietaire_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    proprietaire = relationship("User", back_populates="medias")
    emplacement = Column(String(100))
    notes = Column(String(500))
    date_ajout = Column(DateTime, default=datetime.utcnow)
    date_modification = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    couverture_url = Column(String(500))
    api_source = Column(String(50))
