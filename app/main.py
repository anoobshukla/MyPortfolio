from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, PlainTextResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.data.portfolio import (
    ACHIEVEMENTS,
    BLOG_POSTS,
    CERTIFICATIONS,
    DESIGN_SPEC,
    EDUCATION,
    EXPERIENCE,
    PROFILE,
    PROJECTS,
    SKILLS,
    STACK,
    STATS,
    TESTIMONIALS,
)

app = FastAPI(
    title="Anoop Shukla Portfolio",
    description="Personal portfolio for Anoop Shukla, Software Engineer and Python/Data Engineering specialist.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")


def site_context(request: Request) -> dict:
    return {
        "request": request,
        "profile": PROFILE,
        "stats": STATS,
        "skills": SKILLS,
        "stack": STACK,
        "experience": EXPERIENCE,
        "projects": PROJECTS,
        "featured_projects": [project for project in PROJECTS if project["featured"]],
        "education": EDUCATION,
        "achievements": ACHIEVEMENTS,
        "certifications": CERTIFICATIONS,
        "testimonials": TESTIMONIALS,
        "blog_posts": BLOG_POSTS,
        "design_spec": DESIGN_SPEC,
    }


@app.get("/", response_class=HTMLResponse)
async def home(request: Request) -> HTMLResponse:
    return templates.TemplateResponse("index.html", site_context(request))


@app.get("/projects/{slug}", response_class=HTMLResponse)
async def project_detail(request: Request, slug: str) -> HTMLResponse:
    project = next((item for item in PROJECTS if item["slug"] == slug), None)
    if project is None:
        return templates.TemplateResponse("404.html", {"request": request}, status_code=404)
    context = site_context(request)
    context["project"] = project
    return templates.TemplateResponse("project_detail.html", context)


@app.get("/blog/{slug}", response_class=HTMLResponse)
async def blog_detail(request: Request, slug: str) -> HTMLResponse:
    post = next((item for item in BLOG_POSTS if item["slug"] == slug), None)
    if post is None:
        return templates.TemplateResponse("404.html", {"request": request}, status_code=404)
    context = site_context(request)
    context["post"] = post
    return templates.TemplateResponse("blog_detail.html", context)


@app.post("/contact")
async def contact(
    name: str = Form(...),
    email: str = Form(...),
    message: str = Form(...),
) -> dict:
    # Replace this print with SendGrid, Resend, or database persistence when ready.
    print({"name": name, "email": email, "message": message})
    return {"ok": True, "message": "Thanks. Your message has been received."}


@app.get("/robots.txt", response_class=PlainTextResponse)
async def robots() -> str:
    return "User-agent: *\nAllow: /\nSitemap: https://anoop-shukla.com/sitemap.xml\n"


@app.get("/sitemap.xml")
async def sitemap() -> Response:
    urls = [
        "https://anoop-shukla.com/",
        *[f"https://anoop-shukla.com/projects/{project['slug']}" for project in PROJECTS],
        *[f"https://anoop-shukla.com/blog/{post['slug']}" for post in BLOG_POSTS],
    ]
    body = "\n".join(
        [
            '<?xml version="1.0" encoding="UTF-8"?>',
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
            *[f"<url><loc>{url}</loc></url>" for url in urls],
            "</urlset>",
        ]
    )
    return Response(content=body, media_type="application/xml")
