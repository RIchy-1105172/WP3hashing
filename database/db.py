import sqlite3
from flask import g
from config import Config

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(Config.DATABASE_PATH)
        g.db.row_factory = sqlite3.Row
        return g.db

def close_connection(exception=None):
    db = g.pop('_database', None)
    if db is not None:
        db.close()

def init_db():
    try:
        # Connect, Cursor
        conn = get_db()
        cursor = conn.cursor()

        drop_tables(cursor)

        # Create tables
        create_user_table(cursor)
        create_type_beperking_table(cursor)
        create_intensiteit_beperking_table(cursor)
        create_beperking_table(cursor)
        create_ervaringsdeskundige_table(cursor)
        create_ervaringsdeskundige_beperking_table(cursor)
        create_status_onderzoek_table(cursor)
        create_type_onderzoek_table(cursor)
        create_locaties_table(cursor)
        create_onderzoek_table(cursor)
        create_organisatie_table(cursor)
        create_deelname_onderzoek_table(cursor)
        create_contactpersoon_table(cursor)
        create_contactpersoon_organisatie_table(cursor)

        # Commit, Close
        conn.commit()
        print('Successfully created database and tables!')
    except Exception as e:
        conn.rollback()
        print(f'Error: {e}')
    finally:
        conn.close()

def drop_tables(cursor):
    cursor.execute('DROP TABLE IF EXISTS users')
    cursor.execute('DROP TABLE IF EXISTS type_beperking')
    cursor.execute('DROP TABLE IF EXISTS intensiteit_beperking')
    cursor.execute('DROP TABLE IF EXISTS beperking')
    cursor.execute('DROP TABLE IF EXISTS ervaringsdeskundigen')
    cursor.execute('DROP TABLE IF EXISTS ervaringsdeskundige_beperkingen')
    cursor.execute('DROP TABLE IF EXISTS status_onderzoek')
    cursor.execute('DROP TABLE IF EXISTS type_onderzoek')
    cursor.execute('DROP TABLE IF EXISTS onderzoeken')
    cursor.execute('DROP TABLE IF EXISTS organisaties')
    cursor.execute('DROP TABLE IF EXISTS deelname_onderzoek')
    cursor.execute('DROP TABLE IF EXISTS contactpersoon')
    cursor.execute('DROP TABLE IF EXISTS contactpersoon_organisatie')
    cursor.execute('DROP TABLE IF EXISTS locaties')

def create_status_onderzoek_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS status_onderzoek (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            beschrijving TEXT
        )
    ''')

def create_user_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        email TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        voornaam TEXT NOT NULL,
        achternaam TEXT NOT NULL,
        postcode TEXT,
        geslacht TEXT,
        telefoonnummer TEXT,
        geboortedatum DATE,
        user_status INTEGER,
        is_mod BOOLEAN DEFAULT 0,
        is_admin BOOLEAN DEFAULT 0,
        FOREIGN KEY (user_status) REFERENCES status_onderzoek(user_id)
    )
    ''')

def create_type_beperking_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS type_beperking (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT NOT NULL
    )
    ''')

def create_intensiteit_beperking_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS intensiteit_beperking (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT NOT NULL
    )
    ''')

def create_beperking_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS beperking (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        naam TEXT NOT NULL,
        beschrijving TEXT,
        type_beperking_id INTEGER,
        FOREIGN KEY (type_beperking_id) REFERENCES type_beperking(id)
    )
    ''')

def create_ervaringsdeskundige_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ervaringsdeskundigen (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL UNIQUE,
            gebruikte_hulpmiddelen TEXT,
            kort_voorstellen TEXT,
            bijzonderheden TEXT,
            akkoord_met_voorwaarden BOOLEAN DEFAULT 0,
            heeft_toezichthouder BOOLEAN DEFAULT 0,
            naam_voogd_of_toezichthouder TEXT,
            emailadres_voogd_of_toezichthouder TEXT,
            telefoonnummer_voogd_of_toezichthouder TEXT,
            voorkeur_benadering TEXT,
            type_onderzoek TEXT,
            bijzonderheden_beschikbaarheid TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')

def create_ervaringsdeskundige_beperking_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ervaringsdeskundige_beperkingen (
        ervaringsdeskundige_id INTEGER,
        beperking_id INTEGER,
        intensiteit_beperking_id INTEGER,
        PRIMARY KEY (ervaringsdeskundige_id, beperking_id),
        FOREIGN KEY (ervaringsdeskundige_id) REFERENCES ervaringsdeskundige (id),
        FOREIGN KEY (beperking_id) REFERENCES beperking(id),
        FOREIGN KEY (intensiteit_beperking_id) REFERENCES intensiteit_beperking(id)
        )
    ''')

def create_type_onderzoek_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS type_onderzoek (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            beschrijving TEXT
        )
    ''')

def create_organisatie_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS organisaties (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            naam TEXT NOT NULL UNIQUE,
            type TEXT,
            website TEXT,
            beschrijving TEXT,
            email TEXT,
            telefoonnummer INTEGER,
            overige_details TEXT
        )
    ''')

def create_locaties_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS locaties (
            locatie_id INTEGER PRIMARY KEY AUTOINCREMENT,
            naam TEXT NOT NULL,
            beschrijving TEXT,
            postcode TEXT,
            huisnummer TEXT,
            stad TEXT,
            provincie TEXT
        )
    ''')

def create_onderzoek_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS onderzoeken (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            organisatie_id INTEGER,
            beschikbaar BOOLEAN DEFAULT 0,
            beschrijving TEXT,
            datum_vanaf DATE DEFAULT CURRENT_TIMESTAMP,
            datum_tot DATE,
            locatie_id INTEGER,
            met_beloning BOOLEAN DEFAULT 0,
            beloning TEXT,
            type_beperking_id INTEGER NOT NULL,
            beperking_id INTEGER,
            doelgroep_leeftijd_van INTEGER, 
            doelgroep_leeftijd_tot INTEGER,
            status_onderzoek_id INTEGER,
            type_onderzoek_id INTEGER,
            FOREIGN KEY (organisatie_id) REFERENCES organisaties(id)
            FOREIGN KEY (type_beperking_id) REFERENCES type_beperking(id)
            FOREIGN KEY (beperking_id) REFERENCES beperking(id)
            FOREIGN KEY (status_onderzoek_id) REFERENCES status_onderzoek(id),
            FOREIGN KEY (type_onderzoek_id) REFERENCES type_onderzoek(id),
            FOREIGN KEY (locatie_id) REFERENCES locaties(locatie_id)
        )
    ''')

def create_deelname_onderzoek_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS deelname_onderzoek (
    deelname_id INTEGER,
    onderzoek_id INTEGER,
    deelname_status INTEGER,
    PRIMARY KEY (deelname_id, onderzoek_id),
    FOREIGN KEY (deelname_id) REFERENCES users(id),
    FOREIGN KEY (onderzoek_id) REFERENCES onderzoeken(id),
    FOREIGN KEY (deelname_status) REFERENCES status_onderzoek(id)
    )''')

def create_contactpersoon_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contactpersoon (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        voornaam TEXT NOT NULL,
        achternaam TEXT NOT NULL,
        telefoonnummer INTEGER,
        email TEXT
        )
    ''')

def create_contactpersoon_organisatie_table(cursor):
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS contactpersoon_organisatie (
        organisatie_id INTEGER,
        contactpersoon_id INTEGER,
        PRIMARY KEY (organisatie_id, contactpersoon_id),
        FOREIGN KEY (organisatie_id) REFERENCES organisaties(id),
        FOREIGN KEY (contactpersoon_id) REFERENCES contactpersoon(id)
    )
    ''')

if __name__ == '__main__':
    init_db()