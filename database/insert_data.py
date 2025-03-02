import json
from database.database import get_db


ervarings_deskundigen_json = 'ervaringsdeskundigen.json'

def insert_into_ervaringsdeskundigen():
    db = get_db()
    cursor = db.cursor()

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

    for persoon in data:
        cursor.execute(query, (
            persoon["voornaam"], persoon["achternaam"], persoon["postcode"], persoon["geslacht"],
            persoon["emailadres"], persoon["telefoonnummer"], persoon["geboortedatum"], persoon["type_beperking"],
            persoon["gebruikte_hulpmiddelen"], persoon["kort_voorstellen"], persoon["bijzonderheden"],
            persoon["akkoord_met_voorwaarden"], persoon["toezichthouder"], persoon["naam_voogd_of_toezichthouder"],
            persoon["emailadres_voogd_of_toezichthouder"], persoon["telefoonnummer_voogd_of_toezichthouder"],
            persoon["voorkeur_benadering"], persoon["type_onderzoek"], persoon["bijzonderheden_beschikbaarheid"]
        ))

    db.commit()
    db.close()
    print("Data succesvol toegevoegd aan de database.")

if __name__ == '__main__':
    insert_into_ervaringsdeskundigen()