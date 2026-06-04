# Anoop Shukla Portfolio

A Python-first personal portfolio built with FastAPI, Jinja templates, Tailwind CSS, and small progressive JavaScript enhancements.

## Why This Stack

This project intentionally uses FastAPI because it matches Anoop's backend, Python, API, data engineering, and automation positioning. The site is easy to understand, easy to extend, and suitable for interviews because the architecture stays close to production Python web services.

## Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`.

## Content Management

Most site content lives in `app/data/portfolio.py`.

Update these lists as your career grows:

- `PROJECTS`
- `EXPERIENCE`
- `SKILLS`
- `BLOG_POSTS`
- `CERTIFICATIONS`
- `ACHIEVEMENTS`
- `TESTIMONIALS`

Blog detail pages are static Jinja templates generated from `BLOG_POSTS` for now. A later version can move this to Markdown, SQLite, PostgreSQL, or a small admin dashboard.

## Deployment

Recommended Python-friendly hosts:

- Render
- Railway
- Fly.io
- DigitalOcean App Platform

Start command:

```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

## SEO Strategy

- Server-rendered pages with FastAPI + Jinja.
- Descriptive title, meta description, canonical URL, Open Graph, and Twitter card tags.
- JSON-LD `Person` schema on the homepage.
- `robots.txt` and `sitemap.xml` routes.
- Portfolio copy targets recruiter searches for Software Engineer, Python Developer, Data Engineer, Web Scraping Engineer, Full Stack Developer, and AI Engineer.

## Design System

- Palette: Paper `#f7f4ef`, Ink `#101418`, Signal Teal `#1d8a8a`, Ember `#c67b35`, Moss `#62705a`.
- Typography: Inter via system fallback, with bold display sizing for hero and section headings.
- UI style: premium, clean, trustworthy, accessible, light/dark mode, responsive layout.
