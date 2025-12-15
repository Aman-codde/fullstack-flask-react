# Flask Form Session App

A simple Flask app to learn:
- Flask routing
- HTML forms
- POST requests
- Session storage

---

## What this app does

- Shows a form to enter name and email
- Stores submitted data in Flask session
- Displays stored data on another page

---

## Endpoints

- `/` → Form page  
- `/submit` → Handles form submission (POST)  
- `/view` → Shows data from session  

---

## How to run

```bash
python3 -m venv venv
source venv/bin/activate
pip install flask
python app.py
