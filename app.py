from flask import Flask, render_template, request, redirect, url_for, Response
import sqlite3
import subprocess
import platform
import csv
import io

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("tickets.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titre TEXT NOT NULL,
            description TEXT NOT NULL,
            categorie TEXT NOT NULL,
            priorite TEXT NOT NULL,
            statut TEXT NOT NULL DEFAULT 'Ouvert'
        )
    """)
    conn.commit()
    conn.close()

# Fonction 1 : Suggestion de solution dkiya 3la hsab l-mochkil
def suggerer_solution(titre, description, categorie):
    texte = (titre + " " + description).lower()
    if "wifi" in texte or "wi-fi" in texte or "internet" in texte or "réseau" in texte:
        return "💡 Vérifier le câble RJ45, tester 'ping 8.8.8.8', et redémarrer le point d'accès / carte réseau."
    elif "imprimante" in texte or "impression" in texte:
        return "💡 Vérifier le spouleur d'impression Windows, l'adresse IP de l'imprimante et le niveau d'encre/papier."
    elif "mot de passe" in texte or "compte" in texte or "accès" in texte:
        return "💡 Vérifier le compte dans Active Directory, réinitialiser le mot de passe et vérifier les droits."
    elif "lent" in texte or "pc" in texte or "écran" in texte:
        return "💡 Vérifier le Gestionnaire des tâches (CPU/RAM), fermer les processus lourds et redémarrer le poste."
    elif categorie == "Logiciel":
        return "💡 Vérifier les mises à jour de l'application, vider le cache ou réinstaller le logiciel."
    return "💡 Contacter l'utilisateur pour préciser l'erreur et vérifier les logs système."

# Fonction 2 : Diagnostic Ping direct
def tester_ping(hote):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    try:
        output = subprocess.check_output(["ping", param, "1", hote], stderr=subprocess.STDOUT, universal_newlines=True, timeout=3)
        if "TTL=" in output or "ttl=" in output:
            return f"✅ {hote} est EN LIGNE (Réponse OK)"
        return f"⚠️ {hote} : Réponse incertaine"
    except Exception:
        return f"❌ {hote} est HORS LIGNE (Injoignable)"

@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db()
    ping_result = None

    if request.method == "POST":
        if "hote_ping" in request.form:
            hote = request.form["hote_ping"].strip()
            if hote:
                ping_result = tester_ping(hote)
        else:
            titre = request.form["titre"]
            description = request.form["description"]
            categorie = request.form["categorie"]
            priorite = request.form["priorite"]
            conn.execute(
                "INSERT INTO tickets (titre, description, categorie, priorite) VALUES (?, ?, ?, ?)",
                (titre, description, categorie, priorite)
            )
            conn.commit()
            conn.close()
            return redirect(url_for("index"))

    rows = conn.execute("SELECT * FROM tickets ORDER BY id DESC").fetchall()
    tickets = []
    for r in rows:
        t = dict(r)
        t["suggestion"] = suggerer_solution(t["titre"], t["description"], t["categorie"])
        tickets.append(t)

    total = len(tickets)
    ouverts = sum(1 for t in tickets if t["statut"] == "Ouvert")
    resolus = sum(1 for t in tickets if t["statut"] == "Résolu")
    conn.close()
    return render_template("index.html", tickets=tickets, total=total, ouverts=ouverts, resolus=resolus, ping_result=ping_result)

@app.route("/resoudre/<int:id>")
def resoudre(id):
    conn = get_db()
    conn.execute("UPDATE tickets SET statut = 'Résolu' WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/supprimer/<int:id>")
def supprimer(id):
    conn = get_db()
    conn.execute("DELETE FROM tickets WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

# Fonction 3 : Export Excel / CSV
@app.route("/export")
def export_csv():
    conn = get_db()
    tickets = conn.execute("SELECT * FROM tickets ORDER BY id DESC").fetchall()
    conn.close()

    output = io.StringIO()
    writer = csv.writer(output, delimiter=";")
    writer.writerow(["ID", "Titre", "Catégorie", "Description", "Priorité", "Statut"])
    for t in tickets:
        writer.writerow([t["id"], t["titre"], t["categorie"], t["description"], t["priorite"], t["statut"]])

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={"Content-Disposition": "attachment;filename=rapport_tickets_glpi.csv"}
    )

if __name__ == "__main__":
    init_db()
    app.run(debug=True)

