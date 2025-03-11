from database.db import get_db


def __init__(self):
    database = get_db()

def show_all_profiles(self):
    result = self.cursor.execute("SELECT voornaam, achternaam, postcode, emailadres, telefoonnummer, geboortedatum FROM ervaringsdeskundigen").fetchall()
    return result

def show_profile(self):
    result = self.cursor.execute("SELECT voornaam, achternaam, postcode, geslacht, emailadres, telefoonnummer, geboortedatum, type_beperking, kort_voorstellen, bijzonderheden, toezichthouder, naam_voogd_of_toezichthouder, emailadres_voogd_of_toezichthouder, tlefoonnummer_voogd_of_toezichthouder, voorkeur_benadering, type_onderzoek FROM ervaringsdeskundigen").fetchall()
    return result
