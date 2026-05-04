async function loadContacts() {
    let response = await fetch("/contacts");
    let contacts = await response.json();

    let contactList = document.getElementById("contactList");
    contactList.innerHTML = "";

    contacts.forEach(contact => {
        let div = document.createElement("div");
        div.className = "contact-card";

        div.innerHTML = `
            <p><strong>Name:</strong> ${contact.name}</p>
            <p><strong>Phone:</strong> ${contact.phone}</p>
            <p><strong>Email:</strong> ${contact.email}</p>
            <button onclick="deleteContact(${contact.id})">Delete</button>
        `;

        contactList.appendChild(div);
    });
}

async function addContact() {
    let name = document.getElementById("name").value;
    let phone = document.getElementById("phone").value;
    let email = document.getElementById("email").value;

    if (!name || !phone || !email) {
        alert("All fields are required!");
        return;
    }

    await fetch("/contacts", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, phone, email })
    });

    document.getElementById("name").value = "";
    document.getElementById("phone").value = "";
    document.getElementById("email").value = "";

    loadContacts();
}

async function deleteContact(id) {
    await fetch(`/contacts/${id}`, {
        method: "DELETE"
    });

    loadContacts();
}

window.onload = loadContacts;