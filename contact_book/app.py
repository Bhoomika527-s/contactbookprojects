from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import webbrowser
import threading

app = Flask(__name__)

# Auto open browser
def open_browser():
    webbrowser.open("http://127.0.0.1:5000")


# DB connection
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="contact_book"
    )


# VIEW CONTACTS
@app.route("/")
def index():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM contacts")
    contacts = cursor.fetchall()
    conn.close()
    return render_template("index.html", contacts=contacts)


# ADD CONTACT
@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    phone = request.form["phone"]
    email = request.form["email"]
    address = request.form["address"]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO contacts (name, phone, email, address) VALUES (%s, %s, %s, %s)",
        (name, phone, email, address)
    )
    conn.commit()
    conn.close()

    return redirect(url_for("index"))


# DELETE CONTACT
@app.route("/delete/<int:id>")
def delete(id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM contacts WHERE id=%s", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for("index"))


if __name__ == "__main__":
    threading.Timer(1.5, open_browser).start()
    app.run(debug=True)