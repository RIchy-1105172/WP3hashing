### wp3-2025-starter
Template voor WP3 opdracht "Accessibility Hub". Vul dit document aan zoals beschreven in eisen rondom opleveren (zie ook de [opdracht](CASUS.md)) 

### Stappen om app te runnen:
  - Maak een venv (python3 -m venv venv)
  - activeer venv (source venv/bin/activate)
  - installeer requirements (pip install -r requirements.txt)
  - Creeer database en voeg data toe
    - Open het bestand database/insert_data.py
    - Als je het bestand start en dit krijgt te zien is het gelukt:
      "Successfully created database and tables!
          Passwords updated successfully.
          Data succesvol toegevoegd aan de database."
    - Als het bestand start als een flask server heeft het de verkeerde configuratie
        - Ga naar "edit" in configuration
        - gebruik de default Python bij RUN
        - selecteer het bestand "insert_data.py" bij script
        - selecteer de folder "database" bij working directory
        - Bij environment variables moet staan "PYTHONUNBUFFERED=1" als dat er niet staat moet je het toevoegen
        - run deze configuratie voor insert_data.py
        - ![img.png](static/images/img.png)
  - run app en ga naar (http://127.0.0.1:5000)
  - het zou je moeten redirecten naar de respectieve pagina
    - geen account of uitgelogd (http://127.0.0.1:5000/login)
    - voor ervaringsdeskundige (http://127.0.0.1:5000/user_dashboard)
    - voor beheerders (http://127.0.0.1:5000/beheerder/dashboard)

### Routes:
  - http://127.0.0.1:5000/ (index)
  - http://127.0.0.1:5000/login (inloggen)
  - http://127.0.0.1:5000/register (registreren)
  - http://127.0.0.1:5000/logout (uitloggen)
  - http://127.0.0.1:5000/user_dashboard (dashboard van ervaringdeskundige)
  - http://127.0.0.1:5000/personal_profile (profiel pagina van gebruiker)
  - http://127.0.0.1:5000/profile_list (overzicht van alle gebruikers)
  - http://127.0.0.1:5000/ervaringsdeskundige (toevoegen van ervaringsdeskundige)
  - http://127.0.0.1:5000/beheerder/dashboard (dashboard voor beheerder)
    - informatie over onderzoeken/ervaringsdeskundige en goedkeuren/afkeuren ervan
  - http://127.0.0.1:5000/beheerder/overview (overzicht van alle beheerders)
    - informatie van beheerders zien
    - toevoegen van een beheerder
  - http://127.0.0.1:5000/beheerder/ervaringdeskundige/overview (overzicht van alle ervaringsdeskundige)
    - informatie van ervaringdeskundige zien
  - http://127.0.0.1:5000/beheerder/onderzoeken/overview (overzicht van alle onderzoeken)
    - informatie van onderzoeken zien
  - http://127.0.0.1:5000/beheerder/profile/<int:user_id> (details van gebruiker inzien)
    - moderators naar admin of admin naar moderator knop
    - zien welke onderzoeken hij van deel uit maakt

### POST `/api/onderzoek`
  **Headers:**
  {
    "X-API-KEY": "your_api_key_here",
    "Content-Type": "application/json"
  }
  
  BODY:
  {
    "organisatie_id": 1,
    "beschikbaar": true,
    "beschrijving": "Testonderzoek over toegankelijkheid",
    "datum_vanaf": "2025-04-01",
    "datum_tot": "2025-06-01",
    "locatie": "Amsterdam",
    "met_beloning": true,
    "beloning": "€50 cadeaukaart",
    "type_beperking_id": 2,
    "doelgroep_leeftijd_van": 18,
    "doelgroep_leeftijd_tot": 65,
    "status_onderzoek_id": 1,
    "type_onderzoek_id": 3
  }
  
  RESPONSE:
  {
    "message": "Onderzoek aangemaakt",
    "onderzoek_id": 15
  }
  
  
  PATCH /api/onderzoeken/<id>/status
  **Headers:**
  {
    "X-API-KEY": "your_api_key_here",
    "Content-Type": "application/json"
  }
  
  Response:
  {
    "message": "Onderzoek closed successfully"
  }

sources:
https://www.w3schools.com/howto/howto_css_cards.asp