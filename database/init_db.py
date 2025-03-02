import sqlite3
from config import DATABASE

def init_db():
    #Connect, Cursor
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    #"Change"
    create_beheerder_table(cursor)
    create_ervaringsdeskundige_table(cursor)
    create_onderzoek_table(cursor)

    #Commit, Close
    conn.commit()
    conn.close()

def create_user_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        email TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
    )
    ''')

def create_beheerder_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS beheerders (
        
        )
    ''')

def create_ervaringsdeskundige_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ervaringsdeskundigen (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            voornaam TEXT NOT NULL,
            achternaam TEXT NOT NULL,
            postcode TEXT,
            geslacht TEXT,
            emailadres TEXT NOT NULL UNIQUE,
            telefoonnummer TEXT,
            geboortedatum DATE,
            gebruikte_hulpmiddelen TEXT,
            kort_voorstellen TEXT,
            bijzonderheden TEXT,
            akkoord_met_voorwaarden BOOLEAN DEFAULT 0,
            toezichthouder BOOLEAN DEFAULT 0,
            naam_voogd_of_toezichthouder TEXT,
            emailadres_voogd_of_toezichthouder TEXT,
            telefoonnummer_voogd_of_toezichthouder TEXT,
            voorkeur_benadering TEXT,
            type_onderzoek TEXT,
            bijzonderheden_beschikbaarheid TEXT
            FOREIGN 
        )
    ''')

def create_type_beperking_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS type_beperking (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT NOT NULL,
    )
    ''')

def create_intensiteit_beperking_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS intensiteit_beperking (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT NOT NULL,
    )
    ''')

def create_beperking_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS beperkingen (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        naam TEXT NOT NULL,
        FOREIGN KEY (type_beperking_id) REFERENCES type_beperking(id),
        FOREIGN KEY (intensiteit_beperking_id) REFERENCES intensiteit_beperking(id),
    )
    ''')

def create_status_onderzoek_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS status_onderzoek (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            beschrijving TEXT,
        )
    ''')

def create_type_onderzoek_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS type_onderzoek (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            beschrijving TEXT,
        )
    ''')

def create_onderzoek_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS onderzoeken (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            beschikbaar BOOLEAN DEFAULT 0,
            beschrijving TEXT,
            datum_vanaf DATE DEFAULT CURRENT_TIMESTAMP,
            datum_tot DATE,
            locatie TEXT,
            met_beloning BOOLEAN DEFAULT 0,
            beloning TEXT,
            doelgroep_leeftijd_van INTEGER, 
            doelgroep_leeftijd_van INTEGER,
            FOREIGN KEY (status_onderzoek_id) REFERENCES status_onderzoek(id),
            FOREIGN KEY (type_onderzoek_id) REFERENCES type_onderzoek(id),
        )
    ''')

def create_contactpersoon_organisatie_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS contactpersoon_organisatie (
    )
    ''')

def create_organisatie_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS organisaties (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL UNIQUE,
            website TEXT,
            beschrijving TEXT,
            FOREIGN KEY (contactpersoon_organisatie_id) REFERENCES contactpersoon_organisatie(id),
            email TEXT,
            telefoonnummer INTEGER,
            overige details TEXT,
        )
    ''')

if __name__ == '__main__':
    init_db()

