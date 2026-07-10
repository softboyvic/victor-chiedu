# Portfolio — Django + Bootstrap 5 + Three.js

A narrative, single-page portfolio for a Mobile / Web / AI Agent Automation
developer. The hero features a live 3D node-network (Three.js) that starts
as three separate clusters — mobile, web, AI agents — and visually merges
into one connected system as you scroll into the About section.

## What's included

```
portfolio_preview.html          ← standalone single-file preview (open directly in a browser, no server needed)

django_portfolio/                ← full Django project, ready to run
├── manage.py
├── requirements.txt
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── portfolio/
    ├── models.py                ← ContactMessage + Project models
    ├── forms.py                 ← ContactForm (ModelForm)
    ├── views.py                 ← index + contact views
    ├── urls.py
    ├── admin.py                 ← manage messages/projects from /admin/
    ├── templates/portfolio/index.html
    └── static/portfolio/
        ├── css/style.css
        └── js/scene.js, ui.js
```

## Quick start (Django version)

```bash
cd django_portfolio
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/
python manage.py runserver
```

Visit `http://127.0.0.1:8000/` for the site and `http://127.0.0.1:8000/admin/`
to manage contact messages and (optionally) projects.

## How the contact form works

The form POSTs to `/contact/`. `ContactForm` (a `ModelForm`) validates the
submission and saves it as a `ContactMessage` row, visible in the Django
admin. On success or failure it redirects back to the homepage with a
message via Django's `messages` framework — you'll want to render those
messages somewhere in the template (e.g. above the form) if you'd like
user-facing confirmation text instead of just the JS status line.

## Making the "Selected work" grid dynamic

Right now the project cards in the template are hardcoded HTML so the page
works even with an empty database. If you'd rather manage them from
`/admin/`, loop over the `projects` context variable (already passed in by
`views.index`) instead:

```django
{% for project in projects %}
  ...
{% endfor %}
```

## Before deploying

- Set `DJANGO_SECRET_KEY` as an environment variable (don't use the dev default).
- Set `DJANGO_DEBUG=False` and `DJANGO_ALLOWED_HOSTS` to your real domain.
- Swap SQLite for Postgres in `config/settings.py`.
- Run `python manage.py collectstatic` and serve `staticfiles/` via your
  web server or a CDN.
- Create a local `.env` from `.env.example` and keep credentials out of Git.
- The app provides `robots.txt` and `sitemap.xml` at the root URL.

## Customizing content

- Swap the placeholder name, projects, timeline copy, and social links in
  `portfolio/templates/portfolio/index.html`.
- Colors and type are defined as CSS variables at the top of
  `portfolio/static/portfolio/css/style.css` — change `--signal`,
  `--circuit`, `--ember` to retheme the whole site in one place.
- The 3D scene (cluster positions, colors, node count) lives in
  `portfolio/static/portfolio/js/scene.js`.
