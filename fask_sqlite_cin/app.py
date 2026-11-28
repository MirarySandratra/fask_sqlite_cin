import os
import sqlite3

from flask import Flask, g, redirect, render_template, request, url_for

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-change-me")

DB_LOCALE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crud_cin.db")

# Colonnes du formulaire, dans l'ordre de la table (hors id et duplicata).
# Le nom de colonne "lieux_naissance" est conservé pour rester compatible
# avec les bases existantes ; le champ du formulaire s'appelle "lieu_naissance".
CHAMPS = [
    ("nom", "nom"),
    ("prenom", "prenom"),
    ("date_naissance", "date_naissance"),
    ("lieu_naissance", "lieux_naissance"),
    ("signe_particulier", "signe_particulier"),
    ("numero_cin", "numero_cin"),
    ("adresse", "adresse"),
    ("arrondissement", "arrondissement"),
    ("profession", "profession"),
    ("nom_pere", "nom_pere"),
    ("nom_mere", "nom_mere"),
    ("fait_a", "fait_a"),
    ("fait_le", "fait_le"),
]
COLONNES = [colonne for _, colonne in CHAMPS]


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_LOCALE)
    return g.db


@app.teardown_appcontext
def fermer_db(_exc):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    with sqlite3.connect(DB_LOCALE) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS crud_cin (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nom TEXT, prenom TEXT, date_naissance DATE, lieux_naissance TEXT,
                signe_particulier TEXT, numero_cin TEXT, adresse TEXT,
                arrondissement TEXT, profession TEXT, nom_pere TEXT, nom_mere TEXT,
                fait_a TEXT, fait_le DATE, duplicata TEXT
            )
            """
        )


def valeurs_formulaire():
    """Lit le formulaire et renvoie les valeurs dans l'ordre de COLONNES + duplicata."""
    valeurs = [request.form.get(champ, "").strip() for champ, _ in CHAMPS]
    duplicata = "Oui" if request.form.get("duplicata") else "Non"
    return valeurs + [duplicata]


@app.route("/")
def acceuil():
    cin = get_db().execute("SELECT * FROM crud_cin").fetchall()
    return render_template("index.html", cin=cin)


@app.route("/register", methods=["GET", "POST"])
def enregistrer():
    if request.method == "POST":
        colonnes = ", ".join(COLONNES + ["duplicata"])
        marques = ", ".join("?" * (len(COLONNES) + 1))
        db = get_db()
        db.execute(
            f"INSERT INTO crud_cin ({colonnes}) VALUES ({marques})",
            valeurs_formulaire(),
        )
        db.commit()
    return redirect(url_for("acceuil"))


@app.route("/update", methods=["GET", "POST"])
def mise_a_jour():
    if request.method == "POST":
        affectations = ", ".join(f"{c}=?" for c in COLONNES + ["duplicata"])
        db = get_db()
        db.execute(
            f"UPDATE crud_cin SET {affectations} WHERE id=?",
            valeurs_formulaire() + [request.form["id"]],
        )
        db.commit()
    return redirect(url_for("acceuil"))


@app.route("/supprimer/<int:id>", methods=["GET", "POST"])
def supprimer(id):
    db = get_db()
    db.execute("DELETE FROM crud_cin WHERE id = ?", (id,))
    db.commit()
    return redirect(url_for("acceuil"))


init_db()

if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
