import sqlite3

DATABASE = 'database.db'

def create_ervaringsdeskundigen_table():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS ervaringsdeskundigen (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        voornaam TEXT NOT NULL,
        achternaam TEXT NOT NULL,
        postcode TEXT,
        geslacht TEXT,
        emailadres TEXT UNIQUE NOT NULL,
        telefoonnummer TEXT,
        geboortedatum DATE,
        type_beperking TEXT,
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
    )
    ''')
    conn.commit()
    conn.close()



if __name__ == '__main__':
    create_ervaringsdeskundigen_table()
    print("Database and table created successfully.")

