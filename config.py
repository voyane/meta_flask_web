#Configurações

import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.urandom(24)  # Gera uma chave secreta para sessões
    SQLALCHEMY_DATABASE_URI = "postgresql+psycopg2://postgres:1234@localhost:5432/meta_web"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
