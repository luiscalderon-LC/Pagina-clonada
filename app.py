from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(
    __name__,
    template_folder="CloudContacts/templates",
    static_folder="CloudContacts/dist",
    static_url_path="/static"
)

def conectar():
    return mysql.connector.connect(
        host="localhost",
        port=3309,
        user="root",
        password="1234",
        database="cloudcontacts"
    )

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/contacts", methods=["GET", "POST"])
def contacts():
    if request.method == "POST":
        nombre = request.form["nombre"]
        correo = request.form["correo"]
        telefono = request.form["telefono"]
        mensaje = request.form["mensaje"]

        con = conectar()
        cursor = con.cursor()
        cursor.execute(
            "INSERT INTO contactos(nombre, correo, telefono, mensaje) VALUES (%s, %s, %s, %s)",
            (nombre, correo, telefono, mensaje)
        )
        con.commit()
        cursor.close()
        con.close()

        return redirect("/contacts")

    con = conectar()
    cursor = con.cursor(dictionary=True)
    cursor.execute("SELECT * FROM contactos ORDER BY id DESC")
    contactos = cursor.fetchall()
    cursor.close()
    con.close()

    return render_template("contacts.html", contactos=contactos)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)