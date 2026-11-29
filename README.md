# BookNest: Django Bookshop Website

Devishi Grover -2502140132
Aryan Jaiswal -2502140138
Krish Bansal - 2502140033
Mohit Bhawnani - 2502140044
Vibhor - 2502140133

## Objective
Build a multi-page Django website that demonstrates URL routing, views, template inheritance, static files and form handling.

## Theme / Reference
An online bookshop (layout inspired by general e-commerce stores such as Flipkart and Amazon). Own branding, text and CSS-drawn book covers; no third-party logos or assets.

## Pages and URLs
| Page | URL | Template |
|---|---|---|
| Home | `/` | `home.html` |
| Books (content page A) | `/books/` | `books.html` |
| Book detail (content page B) | `/books/<slug>/` | `book_detail.html` |
| About | `/about/` | `about.html` |
| Contact | `/contact/` | `contact.html` |
| Login | `/login/` | `login.html` |
| Sign Up | `/signup/` | `signup.html` |

## Navigation flow
- Home -> category / book spine / book card -> Books or Book detail
- Books -> book card -> Book detail -> related books, back to Books
- Header (every page): Home, Books, About, Contact, Log in, Sign up
- Login <-> Sign Up (link to each other), both link back to Home
- Logo on every page -> Home

## Features
- Shared header and footer via `base.html` (`{% extends %}`, `{% block content %}`)
- Responsive header with mobile menu
- Search and category filter on Books
- Sign Up with server-side validation, password-match check, Django password validators and hashed passwords (`User.objects.create_user`)
- Login with Django authentication; Log out via POST
- Contact form validated on the server (demo only, nothing stored)
- `{% csrf_token %}` on every POST form; `{% url %}` used for all links

## Technologies
Python 3, Django 5, HTML5, CSS3, a little JavaScript, SQLite (Django's built-in auth tables only).

## How to run
```bash
git clone https://github.com/krishbansal231-start/booknest-django.git
cd booknest-django
python -m venv .venv
source .venv/bin/activate        
pip install -r requirements.txt
python3 manage.py migrate
python3 manage.py runserver
```
Open http://127.0.0.1:8000/

## Project structure
```
booknest/            settings, root urls
website/
  data.py            book and category data
  forms.py           login and signup forms
  urls.py
  views/             home.py, catalog.py, accounts.py
  templates/website/ base, header, footer, pages
  static/website/    css/, js/, images/
```

## Screenshots
<img width="1512" height="982" alt="Screenshot 2026-11-29 at 9 14 51 PM" src="https://github.com/user-attachments/assets/203cd810-e97b-4069-98ac-4127f59cd07d" />

<img width="1512" height="982" alt="Screenshot 2026-11-29 at 9 14 59 PM" src="https://github.com/user-attachments/assets/84a031a7-0ca2-4d44-9245-3fc599cfb412" />




## Known limitations
- Books are stored in `data.py`, not the database.
- No cart or payment; "Request this book" opens the contact form.
- Contact form is demonstration-only.
