# 📇 Django Contacts App

A simple and user-friendly contact management application built with **Django**.  
This app allows you to **add, edit, view, and delete** contacts — a perfect beginner-friendly CRUD project to practice Django fundamentals.

---

## 🚀 Features

✅ Add new contacts  
✅ View all saved contacts  
✅ Edit existing contact details  
✅ Delete contacts  
✅ Clean and minimal interface using HTML & CSS  

---

## 🛠️ Tech Stack

- **Backend:** Django (Python)
- **Frontend:** HTML, CSS
- **Database:** SQLite (default Django DB)
- **Version Control:** Git & GitHub

---

## ⚙️ Installation Guide

Follow these steps to set up the project locally 👇

### 1️⃣ Clone the repository


git clone https://github.com/<your-username>/<your-repo-name>.git
2️⃣ Navigate to the project folder
cd <your-repo-name>

3️⃣ Create and activate a virtual environment

Windows:

python -m venv venv
venv\Scripts\activate


Mac/Linux:

python3 -m venv venv
source venv/bin/activate

4️⃣ Install dependencies
pip install django

5️⃣ Run migrations
python manage.py migrate

6️⃣ Start the development server
python manage.py runserver


Then visit:
👉 http://127.0.0.1:8000/

🧩 Project Structure
contacts/
│
├── migrations/
├── templates/
│   └── contacts/
│       ├── contact_list.html
│       ├── add_contact.html
│       ├── edit_contact.html
│       └── delete_contact.html
├── forms.py
├── models.py
├── views.py
├── urls.py
│
manage.py
