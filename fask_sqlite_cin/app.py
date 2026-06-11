from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
app.secret_key = "Mon code"

#connection = sqlite3.connect("crud_cin.db")
#connection.execute("CREATE TABLE crud_cin ( id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT,  prenom TEXT,   date_naissance DATE, lieux_naissance TEXT, signe_particulier TEXT, numero_cin TEXT, adresse TEXT, arrondissement TEXT, profession TEXT, nom_pere TEXT, nom_mere TEXT, fait_a TEXT, fait_le DATE, duplicata TEXT )")

db_locale = 'crud_cin.db'


@app.route("/")
def acceuil():
    connection = sqlite3.connect(db_locale)
    cur = connection.cursor()
    req = """SELECT * FROM crud_cin"""
    cur.execute(req)
    cin=cur.fetchall()
    return render_template('index.html', cin = cin)

@app.route('/register', methods=['GET', 'POST'])
def enregistrer():
    if request.method == "POST":
        nom = request.form["nom"]
        prenom = request.form["prenom"]
        date_naissance = request.form["date_naissance"]
        lieu_naissance = request.form["lieu_naissance"]
        signe_particulier = request.form["signe_particulier"]
        numero_cin = request.form["numero_cin"]
        adresse = request.form["adresse"]
        arrondissement = request.form["arrondissement"]
        profession = request.form["profession"]
        nom_pere = request.form["nom_pere"]
        nom_mere = request.form["nom_mere"]
        fait_a = request.form["fait_a"]
        fait_le = request.form["fait_le"]
        duplicata = request.form.get("duplicata")
        if duplicata == None:
            duplicata = "Non"
        else:
            duplicata = "Oui"
        connection = sqlite3.connect(db_locale)
        cur = connection.cursor()
        nb = "SELECT COUNT(*) FROM crud_cin_flask"
        cur.execute(nb)
        result = cur.fetchone()
        a = result[0] + 1
        req = """INSERT INTO crud_cin VALUES ('{id}','{nom}', '{prenom}', '{date_naissance}', '{lieux_naissance}', '{signe_particulier}', '{numero_cin}', '{adresse}', '{arrondissement}', '{profession}', '{nom_pere}', '{nom_mere}', '{fait_a}', '{fait_le}', '{duplicata}')""".format(id = a, nom = nom, prenom = prenom, date_naissance = date_naissance, lieux_naissance = lieu_naissance, signe_particulier=signe_particulier, numero_cin = numero_cin, adresse = adresse, arrondissement = arrondissement, profession = profession, nom_pere = nom_pere, nom_mere = nom_mere, fait_a = fait_a, fait_le = fait_le, duplicata = duplicata)
        #req = """"INSERT INTO crud_cin (nom, prenom, date_naissance, lieux_naissance, numero_cin, adresse, arrondissement, profession, nom_pere, nom_mere, fait_a, fait_le, duplicata) VALUES ({}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {})""", (nom, prenom, date_naissance, lieu_naissance, numero_cin, adresse, arrondissement, profession, nom_pere, nom_mere, fait_a, fait_le, duplicata)
        cur.execute(req)
        connection.commit()
        #connection.close()
        return redirect(url_for('acceuil'))

    

@app.route('/update', methods = ['POST', 'GET'])
def mise_a_jour():
    if request.method == "POST":
        id = request.form["id"]
        nom = request.form["nom"]
        prenom = request.form["prenom"]
        date_naissance = request.form["date_naissance"]
        lieu_naissance = request.form["lieu_naissance"]
        signe_particulier = request.form["signe_particulier"]
        numero_cin = request.form["numero_cin"]
        adresse = request.form["adresse"]
        arrondissement = request.form["arrondissement"]
        profession = request.form["profession"]
        nom_pere = request.form["nom_pere"]
        nom_mere = request.form["nom_mere"]
        fait_a = request.form["fait_a"]
        fait_le = request.form["fait_le"]
        duplicata = request.form.get("duplicata")
        if duplicata == None:
            duplicata = "Non"
        else:
            duplicata = "Oui"
        connection = sqlite3.connect(db_locale)
        cur = connection.cursor()
        #cur.execute(""" UPDATE crud_cin SET ('nom={}', 'prenom={}', 'date_naissance={}', 'lieux_naissance={}', 'numero_cin, adresse={}', 'arrondissement={}', 'profession={}', 'nom_pere={}', 'nom_mere={}', 'fait_a={}', 'fait_le={}', 'duplicata={}') WHERE (id={}) """.format (nom, prenom, date_naissance, lieu_naissance, numero_cin, adresse, arrondissement, profession, nom_pere, nom_mere, fait_a, fait_le, duplicata, id))
        cur.execute("""
                    UPDATE crud_cin SET nom=?, prenom=?, date_naissance=?, lieux_naissance=?, signe_particulier=?, numero_cin=?, 
                    adresse=?, arrondissement=?, profession=?, nom_pere=?, nom_mere=?, fait_a=?, 
                    fait_le=?, duplicata=?
                    WHERE id=?
                    """, (nom, prenom, date_naissance, lieu_naissance, signe_particulier, numero_cin, 
                    adresse, arrondissement, profession, nom_pere, nom_mere, fait_a, 
                    fait_le, duplicata, id))
        connection.commit()
        return redirect(url_for('acceuil'))

@app.route('/supprimer/<string:id>', methods = ['POST', 'GET'])
def supprimer(id):
    connection = sqlite3.connect(db_locale)
    cur = connection.cursor()
    cur.execute('DELETE FROM crud_cin WHERE id = ?', (id,))
    connection.commit()
    #connection.close()
    return redirect(url_for('acceuil'))

if __name__ == "__main__":
    app.run(debug=True)