# -*- coding: utf-8 -*-
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

DB_HOST = "localhost"
DB_USER = "postgres"
DB_PASSWORD = "omar"
DB_NAME = "diabetoweb"

try:
    # Connexion à la base postgres pour vérifier/créer la base diabetoweb
    conn = psycopg2.connect(dbname="postgres", user=DB_USER, password=DB_PASSWORD, host=DB_HOST)
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    cur = conn.cursor()

    cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (DB_NAME,))
    exists = cur.fetchone()
    if not exists:
        cur.execute(f"CREATE DATABASE {DB_NAME}")
        print(f"Base de donnees '{DB_NAME}' creee avec succes.")
    else:
        print(f"La base '{DB_NAME}' existe deja.")
    cur.close()
    conn.close()

except Exception as e:
    print("Erreur lors de la creation de la base :", e)
    exit()

try:
    # Connexion à la base diabetoweb pour créer les tables
    conn = psycopg2.connect(dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD, host=DB_HOST)
    cur = conn.cursor()

    # Création de la table medecins
    cur.execute("""
    CREATE TABLE IF NOT EXISTS medecins (
        id SERIAL PRIMARY KEY,
        username VARCHAR(50) NOT NULL UNIQUE,
        email VARCHAR(100) NOT NULL UNIQUE,
        password TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    cur.execute("CREATE INDEX IF NOT EXISTS idx_medecins_username ON medecins(username)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_medecins_email ON medecins(email)")

    # Création de la table patients
    cur.execute("""
    CREATE TABLE IF NOT EXISTS patients (
        id SERIAL PRIMARY KEY,
        doctorid INTEGER NOT NULL REFERENCES medecins(id) ON DELETE CASCADE,
        name VARCHAR(100) NOT NULL,
        age INTEGER NOT NULL,
        sex VARCHAR(10) CHECK (sex IN ('male', 'female')),
        glucose FLOAT NOT NULL,
        bmi FLOAT NOT NULL,
        bloodpressure FLOAT NOT NULL,
        pedigree FLOAT NOT NULL,
        resultat INTEGER CHECK (resultat IN (0, 1)),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    cur.execute("CREATE INDEX IF NOT EXISTS idx_patients_doctorid ON patients(doctorid)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_patients_resultat ON patients(resultat)")
    cur.execute("CREATE INDEX IF NOT EXISTS idx_patients_created_at ON patients(created_at)")

    # Création de la table predictions
    cur.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id SERIAL PRIMARY KEY,
        patientid INTEGER NOT NULL REFERENCES patients(id) ON DELETE CASCADE,
        result INTEGER CHECK (result IN (0, 1)),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    cur.execute("CREATE INDEX IF NOT EXISTS idx_predictions_patientid ON predictions(patientid)")

    conn.commit()
    print("Tables et index crees avec succes dans la base 'diabetoweb'.")
    cur.close()
    conn.close()

except Exception as e:
    print("Erreur lors de la creation des tables :", e)
