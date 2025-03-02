import json
from flask import Flask
from database.db import get_db

users_json = 'database/json/users.json'
beheerders_json = ''
ervarings_deskundigen_json = 'ervaringsdeskundigen.json'
onderzoeken_json = ''


def load_data_json(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data


def insert_users():
    data = load_data_json(users_json)

    query = '''
        INSERT INTO users (username, email, password, voornaam, achternaam, postcode, geslacht, telefoonnummer, geboortedatum
        ) VALUES (?,?,?,?,?,?,?,?,?)
    '''

    for user in data:
        cursor.execute(query, (
            user['username'], user['email'], user['password'], user['voornaam'],
            user['achternaam'], user['postcode'], user['geslacht'],
            user['telefoonnummer'], user['geboortedatum']))


def insert_beheerders():
    with open(beheerders_json, 'r', encoding='utf-8') as file:
        data = json.load(file)

    query = '''
    INSERT INTO beheerders (
    ) VALUES ()
    '''

    for beheerder in data:
        cursor.execute(query, ())


def insert_evaringsdeskundigen():
    with open(ervarings_deskundigen_json, 'r', encoding='utf-8') as file:
        data = json.load(file)

    query = '''
    INSERT INTO ervaringsdeskundigen (
        voornaam, achternaam, postcode, geslacht, emailadres, telefoonnummer, geboortedatum,
        type_beperking, gebruikte_hulpmiddelen, kort_voorstellen, bijzonderheden, akkoord_met_voorwaarden,
        toezichthouder, naam_voogd_of_toezichthouder, emailadres_voogd_of_toezichthouder,
        telefoonnummer_voogd_of_toezichthouder, voorkeur_benadering, type_onderzoek, bijzonderheden_beschikbaarheid
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    '''

    for ervaringsdeskundige in data:
        cursor.execute(query, (
            ervaringsdeskundige["voornaam"], ervaringsdeskundige["achternaam"], ervaringsdeskundige["postcode"],
            ervaringsdeskundige["geslacht"],
            ervaringsdeskundige["emailadres"], ervaringsdeskundige["telefoonnummer"],
            ervaringsdeskundige["geboortedatum"], ervaringsdeskundige["type_beperking"],
            ervaringsdeskundige["gebruikte_hulpmiddelen"], ervaringsdeskundige["kort_voorstellen"],
            ervaringsdeskundige["bijzonderheden"],
            ervaringsdeskundige["akkoord_met_voorwaarden"], ervaringsdeskundige["toezichthouder"],
            ervaringsdeskundige["naam_voogd_of_toezichthouder"],
            ervaringsdeskundige["emailadres_voogd_of_toezichthouder"],
            ervaringsdeskundige["telefoonnummer_voogd_of_toezichthouder"],
            ervaringsdeskundige["voorkeur_benadering"], ervaringsdeskundige["type_onderzoek"],
            ervaringsdeskundige["bijzonderheden_beschikbaarheid"]
        ))


def insert_onderzoeken():
    with open(onderzoeken_json, 'r', encoding='utf-8') as file:
        data = json.load(file)

    query = '''
    INSERT INTO onderzoeken (
    ) VALUES ()
    '''

    for onderzoek in data:
        cursor.execute(query, ())


if __name__ == '__main__':
    app = Flask(__name__)

    with app.app_context():
        # 5C: Connect, Cursor, Change, Commit, Close
        # Connect
        db = get_db()
        # Cursor
        cursor = db.cursor()

        # Change
        try:
            insert_users()
        except Exception as e:
            print(e)

        # Commit
        db.commit()

        # Close
        cursor.close()
        db.close()
        print("Data succesvol toegevoegd aan de database.")
