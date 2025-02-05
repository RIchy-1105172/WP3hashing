from flask_wtf import FlaskForm
from wtforms import StringField, BooleanField, DateField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Email, Optional

class ErvaringsdeskundigeForm(FlaskForm):
    voornaam = StringField("Voornaam", validators=[DataRequired()])
    achternaam = StringField("Achternaam", validators=[DataRequired()])
    postcode = StringField("Postcode", validators=[DataRequired()])
    geslacht = SelectField("Geslacht", choices=[("Man", "Man"), ("Vrouw", "Vrouw"), ("Anders", "Anders")])
    emailadres = StringField("Emailadres", validators=[Email(), DataRequired()])
    telefoonnummer = StringField("Telefoonnummer", validators=[DataRequired()])
    geboortedatum = DateField("Geboortedatum", validators=[DataRequired()])
    type_beperking = SelectField("Type beperking", choices=[("Beperking1", "Beperking1"), ("Beperking2", "Beperking2")])
    gebruikte_hulpmiddelen = TextAreaField("Gebruikte hulpmiddelen", validators=[Optional()])
    kort_voorstellen = TextAreaField("Kort voorstellen", validators=[Optional()])
    bijzonderheden = TextAreaField("Bijzonderheden", validators=[Optional()])
    akkoord_met_voorwaarden = BooleanField("Akkoord met voorwaarden")
    toezichthouder = BooleanField("Toezichthouder")
    naam_voogd_of_toezichthouder = StringField("Naam voogd/toezichthouder", validators=[Optional()])
    emailadres_voogd_of_toezichthouder = StringField("Emailadres voogd/toezichthouder", validators=[Optional()])
    telefoonnummer_voogd_of_toezichthouder = StringField("Telefoonnummer voogd/toezichthouder", validators=[Optional()])
    voorkeur_benadering = SelectField("Voorkeur benadering", choices=[("Telefonisch", "Telefonisch"), ("Email", "Email")])
    type_onderzoek = SelectField("Type onderzoek", choices=[("Telefonisch", "Telefonisch"), ("Internet", "Internet"), ("Op locatie", "Op locatie")])
    bijzonderheden_beschikbaarheid = TextAreaField("Bijzonderheden beschikbaarheid", validators=[Optional()])
    submit = SubmitField("Opslaan")
