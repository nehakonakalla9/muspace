# MuSpace 🎵

MuSpace is a Django-based web application designed for profile management. This project serves as a demonstration of a full-stack Django application, featuring a dynamic frontend and a backend managed through the Django Admin interface.

## 🚀 Live Demo
The application is live and hosted on Render:
**[https://muspace-mhms.onrender.com/app/](https://muspace-mhms.onrender.com/app/)**

---

## ✨ Features
- **Dynamic Profiles:** Displaying and managing user-specific profiles.
- **Django Admin Integration:** Full CRUD (Create, Read, Update, Delete) capabilities via the admin dashboard.
- **Cloud Deployed:** Production-ready deployment using Gunicorn and Render.
- **Clean Architecture:** Follows Django's MVT (Model-View-Template) design pattern.

---

## 🛠️ Tech Stack
- **Backend:** [Django 6.1](https://www.djangoproject.com/)
- **Language:** Python 3.14
- **Web Server:** [Gunicorn](https://gunicorn.org/)
- **Deployment:** [Render](https://render.com/)
- **Version Control:** Git & GitHub

---

## 💻 Local Installation & Setup

If you want to run this project locally, follow these steps:

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/nehakonakalla9/muspace.git
   cd muspace
   Create a Virtual Environment:
code
Bash
python -m venv venv

# Activate on Windows:
.\venv\Scripts\activate
# Activate on Mac/Linux:
source venv/bin/activate

Install Dependencies:
code

Bash
pip install -r requirements.txt
Run Migrations:
code

Bash
python manage.py migrate
Start the Development Server:
code

Bash
python manage.py runserver
Access the App:
Open your browser and go to http://127.0.0.1:8000/app/



🌐 Deployment Notes
This app is configured for deployment on Render.
Build Command: pip install -r requirements.txt && python manage.py migrate
Start Command: gunicorn muspace.wsgi:application
Allowed Hosts: Configured to accept the Render external hostname.




   
