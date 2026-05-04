from flask import Blueprint, request, jsonify
from config.db import get_connection

contact_routes = Blueprint("contact_routes", __name__)

@contact_routes.route("/contacts", methods=["POST"])
def add_contact():
    data = request.json
    name = data.get("name")
    phone = data.get("phone")
    email = data.get("email")

    if not name or not phone or not email:
        return jsonify({"error": "All fields are required"}), 400

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO contacts (name, phone, email) VALUES (%s, %s, %s)",
                   (name, phone, email))
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Contact added successfully"}), 201


@contact_routes.route("/contacts", methods=["GET"])
def get_contacts():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM contacts ORDER BY created_at DESC")
    contacts = cursor.fetchall()
    cursor.close()
    conn.close()

    return jsonify(contacts), 200


@contact_routes.route("/contacts/<int:contact_id>", methods=["DELETE"])
def delete_contact(contact_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM contacts WHERE id=%s", (contact_id,))
    conn.commit()
    cursor.close()
    conn.close()

    return jsonify({"message": "Contact deleted successfully"}), 200