# Team split (5 members)

Every member owns separate files, so there are no merge conflicts.
Each member works on their own branch and opens a Pull Request.

## Member 1: Project setup, data and documentation
- manage.py, requirements.txt, .gitignore, README.md, TEAM_SPLIT.md
- booknest/__init__.py, settings.py, urls.py, wsgi.py
- website/__init__.py, apps.py, urls.py, data.py, views/__init__.py
- website/static/website/images/.gitkeep

## Member 2: Shared layout (header, footer, base styles)
- website/templates/website/base.html, _header.html, _footer.html, _book_card.html
- website/static/website/css/base.css
- website/static/website/js/nav.js

## Member 3: Home page
- website/views/home.py
- website/templates/website/home.html
- website/static/website/css/home.css

## Member 4: Books, Book detail, About, Contact
- website/views/catalog.py
- website/templates/website/books.html, book_detail.html, about.html, contact.html
- website/static/website/css/catalog.css

## Member 5: Login and Sign Up
- website/forms.py, website/views/accounts.py
- website/templates/website/login.html, signup.html
- website/static/website/css/auth.css

## Order of pushing
1. Member 1 pushes first (everyone needs the project skeleton).
2. Members 2 to 5 then push in any order.
3. Everyone pulls `main` and runs the site before the final screenshots and screen recording.
