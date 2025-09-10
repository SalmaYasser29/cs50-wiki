# CS50 Web Programming with Python and JavaScript

## Project 1: Wiki

This is my implementation of **Project 1: Wiki** for HarvardX CS50’s Web Programming with Python and JavaScript.

### 🔎 Description

A Wikipedia-like online encyclopedia built with **Django**.  
Features include:

- View entries (Markdown converted to HTML)
- Create new pages
- Edit existing pages
- Delete pages
- Search (exact match redirects, partial match shows results)
- Random page
- Sidebar with all entries (updates dynamically when pages are added/deleted)

### 🛠 Technologies

- Python 3
- Django 4.2
- markdown2

### 📂 File Structure

cs50-wiki/ # Django project folder
│ manage.py
│ requirements.txt
│ README.md
│ .gitignore
│
├── wiki/ # Project settings
│ ├── init.py
│ ├── asgi.py
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── encyclopedia/ # Main app
│ ├── init.py
│ ├── admin.py
│ ├── apps.py
│ ├── context_processors.py
│ ├── models.py
│ ├── urls.py
│ ├── util.py
│ ├── views.py
│ ├── tests.py
│ ├── entries/ # Markdown files (data storage)
│ │
│ └── templates/encyclopedia/
│ layout.html
│ index.html
│ entry.html
│ search.html
│ new.html
│ edit.html
│ delete.html
│ error.html
│
└── venv/ # Virtual environment (excluded by .gitignore)

### 🚀 How to Run

1. Clone this repository:

   ```bash
   git clone https://github.com/<your-username>/cs50-wiki.git
   cd cs50-wiki

   ```

2. Create and activate a virtual environment:
   python -m venv venv
   source venv/bin/activate # Mac/Linux
   venv\Scripts\activate # Windows

3. Install dependencies:
   pip install -r requirements.txt

4. Run migrations:
   python manage.py migrate

5. Start the server:
   python manage.py runserver

6. Open in your browser:
   http://127.0.0.1:8000/

### 📌 Notes

All entries are saved as Markdown (.md) files inside encyclopedia/entries/.

Markdown is converted to HTML using markdown2.

Project was developed and tested on Windows.

- This repo contains the encyclopedia app. Video demo: <https://youtu.be/Ox94mGY9e3I?si=fzcA3wL143NlSvJ1>
