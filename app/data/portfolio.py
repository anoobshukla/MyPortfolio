PROFILE = {
    "name": "Anoop Shukla",
    "headline": "Software Engineer building reliable APIs, data pipelines, and automation systems.",
    "subheadline": "Python, FastAPI, Node.js, GCP, scraping automation, telemetry, and AI-ready data infrastructure.",
    "location": "India",
    "email": "anoopshukla453@gmail.com",
    "phone": "+91 8601304930",
    "github": "https://github.com/anoobshukla",
    "github_username": "anoop",
    "linkedin": "https://www.linkedin.com/in/anoop-shukla/",
    "resume_url": "/static/resume/Anoop_Shukla_Resume_2026.pdf",
    "short_bio": (
        "I engineer backend systems and automated data workflows across Python, FastAPI, Node.js, "
        "GCP, scraping tools, and observability stacks."
    ),
    "long_bio": (
        "I am a software engineer with hands-on experience building scalable APIs, automated ETL pipelines, "
        "web scraping systems, report automation, and data ingestion workflows. My work spans Python, FastAPI, "
        "Django, Node.js, SQL, BigQuery, Kafka, Prometheus, Kubernetes, Selenium, Playwright, and Scrapy. "
        "I like turning messy operational workflows into clean, reliable systems that reduce manual effort "
        "and help teams move faster."
    ),
    "elevator_pitch": (
        "I help engineering and data teams automate critical workflows: extracting messy data, shaping it "
        "into reliable pipelines, exposing it through APIs, and making it observable enough to trust."
    ),
    "recruiter_summary": (
        "Backend and data-focused software engineer with production experience in Python, FastAPI, Node.js, "
        "GCP BigQuery, automated ETL, scraping pipelines, and observability workflows. Strong fit for teams "
        "hiring for API development, data engineering, scraping automation, and AI-ready data infrastructure."
    ),
    "cta": "Hire me to build reliable backend and data automation systems.",
    "roles": [
        "Software Engineer",
        "Full Stack Developer",
        "Python Developer",
        "Data Engineer",
        "Web Scraping Engineer",
        "AI Engineer",
    ],
}

STATS = [
    {"value": "80%", "label": "faster report generation"},
    {"value": "$1.2K", "label": "annual licensing savings"},
    {"value": "6+", "label": "production engineering domains"},
    {"value": "Python", "label": "primary engineering language"},
]

SKILLS = [
    {
        "title": "Backend Engineering",
        "items": ["FastAPI", "Django", "Node.js", "Express.js", "REST APIs", "Service Design"],
    },
    {
        "title": "Data Engineering",
        "items": ["ETL Pipelines", "Spark SQL", "Pandas", "NumPy", "BigQuery", "Databricks"],
    },
    {
        "title": "Web Scraping & Automation",
        "items": ["Scrapy", "Selenium", "Playwright", "Data Extraction", "Preprocessing", "Robust Pipelines"],
    },
    {
        "title": "Cloud & Observability",
        "items": ["GCP", "Cloud Storage", "Data Fusion", "Kafka", "Prometheus", "Kubernetes"],
    },
]

STACK = [
    "Python",
    "SQL",
    "JavaScript",
    "FastAPI",
    "Django",
    "Node.js",
    "Express.js",
    "Scrapy",
    "Selenium",
    "Playwright",
    "Spark",
    "Pandas",
    "NumPy",
    "Kafka",
    "Prometheus",
    "GCP",
    "BigQuery",
    "Cloud Storage",
    "Data Fusion",
    "Databricks",
    "MySQL",
    "Redis",
    "Celery",
    "SendGrid",
    "Azure Pipelines",
    "Azure App Services",
    "Git",
]

EXPERIENCE = [
    {
        "role": "Solution Engineer",
        "company": "Appglide",
        "location": "Chennai, India",
        "period": "Apr 2026 - Present",
        "summary": (
            "Maintaining and troubleshooting ingestion pipelines for large-scale network monitoring systems "
            "across distributed infrastructure environments."
        ),
        "bullets": [
            "Managed telemetry and observability workflows involving Kafka, Prometheus, Kubernetes, and monitoring stacks.",
            "Supported reliable collection, processing, and visualization of network telemetry data across distributed systems.",
        ],
        "tags": ["Kafka", "Prometheus", "Kubernetes", "Telemetry", "Data ingestion"],
    },
    {
        "role": "Software Engineer",
        "company": "Invest4Edu",
        "location": "Hyderabad, India",
        "period": "Oct 2024 - Oct 2025",
        "summary": "Built backend APIs, automated cloud analytics pipelines, reporting services, and secure auth workflows.",
        "bullets": [
            "Designed an automated GCP ETL pipeline to extract employee data, apply PII masking, and load curated datasets into BigQuery.",
            "Developed scalable Node.js APIs and optimized MySQL schemas for reliable integrations.",
            "Replaced Power BI with a Python and FastAPI report generation system, reducing generation time by 80% and saving $1,200/year.",
            "Implemented CI/CD through Azure Pipelines and deployed services on Azure App Services.",
            "Built OTP authentication with Django, Redis, Celery, SendGrid, TTL caching, async email delivery, and rate limiting.",
        ],
        "tags": ["FastAPI", "Node.js", "GCP", "BigQuery", "Django", "Redis", "CI/CD"],
    },
    {
        "role": "Data Engineer Intern",
        "company": "Invest4Edu",
        "location": "Hyderabad, India",
        "period": "Aug 2024 - Oct 2024",
        "summary": "Built scraping, preprocessing, API, and data integration workflows for web platform data.",
        "bullets": [
            "Executed advanced scraping and preprocessing with Selenium, Playwright, and Scrapy.",
            "Developed FastAPI services to integrate and update data on web platforms.",
            "Built Python automation pipelines for extraction and integration.",
        ],
        "tags": ["Selenium", "Playwright", "Scrapy", "FastAPI", "Python"],
    },
    {
        "role": "Software Development Intern",
        "company": "Saahas Zero Waste",
        "location": "Bangalore, India",
        "period": "May 2023 - Jul 2023",
        "summary": "Developed Python extraction tools and SQL data solutions for environmental reporting workflows.",
        "bullets": [
            "Built Python applications for extracting data from the CPCB website.",
            "Implemented SQL database solutions for structured data management.",
            "Prepared Excel analysis and reporting outputs for actionable insights.",
        ],
        "tags": ["Python", "SQL", "Data extraction", "Excel"],
    },
]

PROJECTS = [
    {
        "slug": "gcp-etl-analytics-pipeline",
        "title": "Automated GCP ETL & Analytics Pipeline",
        "category": "Data Engineering",
        "featured": True,
        "problem": "Employee data needed to move from raw sources into analytics-ready BigQuery datasets while protecting PII.",
        "solution": "Built an automated extraction, transformation, masking, and loading workflow using GCP services and Python orchestration.",
        "technologies": ["Python", "GCP", "BigQuery", "Cloud Storage", "Data Fusion", "SQL"],
        "image": "/static/images/projects/gcp-etl.svg",
        "github": "https://github.com/anoobshukla",
        "demo": "#contact",
        "learnings": "Designing cloud pipelines around privacy, traceability, and analytics performance.",
        "challenges": "Balancing automated data movement with PII masking and reliable BigQuery loading.",
        "impact": "Analytics-ready data with privacy-aware transformations.",
    },
    {
        "slug": "fastapi-report-generation",
        "title": "FastAPI Report Generation System",
        "category": "Backend",
        "featured": True,
        "problem": "Power BI reporting was slow and created avoidable recurring licensing costs.",
        "solution": "Replaced it with a custom Python and FastAPI report-generation service tailored to business workflows.",
        "technologies": ["Python", "FastAPI", "SQL", "Pandas", "REST APIs"],
        "image": "/static/images/projects/reporting.svg",
        "github": "https://github.com/anoobshukla",
        "demo": "#contact",
        "learnings": "Internal tools win when they map directly to user workflows and operational cost.",
        "challenges": "Maintaining report accuracy while cutting generation time and dependency cost.",
        "impact": "80% faster report generation and $1,200/year saved.",
    },
    {
        "slug": "secure-otp-authentication",
        "title": "Secure OTP Authentication Service",
        "category": "Backend",
        "featured": True,
        "problem": "User login needed low-latency verification with abuse protection and reliable email delivery.",
        "solution": "Built an OTP login flow with TTL caching, async email delivery, and rate limiting.",
        "technologies": ["Django", "Redis", "Celery", "SendGrid", "Python"],
        "image": "/static/images/projects/auth.svg",
        "github": "https://github.com/anoobshukla",
        "demo": "#contact",
        "learnings": "Authentication needs careful boundaries around latency, expiry, retries, and abuse prevention.",
        "challenges": "Coordinating cached OTP expiry, asynchronous delivery, and rate limiting.",
        "impact": "Scalable and secure user verification flow.",
    },
    {
        "slug": "web-scraping-data-integration",
        "title": "Web Scraping & Data Integration Platform",
        "category": "Automation",
        "featured": False,
        "problem": "Web data sources needed repeatable extraction, preprocessing, and API-driven integration.",
        "solution": "Built scraping workflows with Selenium, Playwright, and Scrapy, then exposed cleaned data through FastAPI services.",
        "technologies": ["Scrapy", "Selenium", "Playwright", "FastAPI", "Python"],
        "image": "/static/images/projects/scraping.svg",
        "github": "https://github.com/anoobshukla",
        "demo": "#contact",
        "learnings": "Durable scraping requires selectors, retries, preprocessing, and downstream integration to be designed together.",
        "challenges": "Handling changing web pages, data quality issues, and integration timing.",
        "impact": "Automated extraction and platform updates.",
    },
    {
        "slug": "network-telemetry-ingestion",
        "title": "Network Telemetry Ingestion Workflows",
        "category": "Observability",
        "featured": False,
        "problem": "Distributed network monitoring systems required dependable telemetry collection and processing.",
        "solution": "Supported data ingestion and observability workflows across Kafka, Prometheus, Kubernetes, and monitoring systems.",
        "technologies": ["Kafka", "Prometheus", "Kubernetes", "Monitoring", "Data pipelines"],
        "image": "/static/images/projects/telemetry.svg",
        "github": "https://github.com/anoobshukla",
        "demo": "#contact",
        "learnings": "Observability systems need operational discipline across ingestion, processing, and visualization.",
        "challenges": "Troubleshooting distributed ingestion paths and monitoring reliability.",
        "impact": "More reliable telemetry visibility for infrastructure teams.",
    },
    {
        "slug": "cpcb-data-extraction",
        "title": "CPCB Data Extraction & SQL Reporting",
        "category": "Data Engineering",
        "featured": False,
        "problem": "Environmental reporting data needed structured extraction from public sources and usable analysis outputs.",
        "solution": "Created Python extraction scripts, SQL data management workflows, and Excel reporting outputs.",
        "technologies": ["Python", "SQL", "Excel", "Data extraction"],
        "image": "/static/images/projects/cpcb.svg",
        "github": "https://github.com/anoobshukla",
        "demo": "#contact",
        "learnings": "Simple extraction tools can produce strong business value when paired with clean data modeling.",
        "challenges": "Converting website data into consistent analysis-ready tables.",
        "impact": "Faster reporting and actionable insights.",
    },
]

EDUCATION = [
    {
        "degree": "Master of Technology, Environmental Engineering",
        "school": "National Institute of Technology Karnataka, Surathkal",
        "period": "Aug 2022 - Jul 2024",
    },
    {
        "degree": "Bachelor of Technology",
        "school": "United College of Engineering and Research, Prayagraj, Naini",
        "period": "Aug 2015 - May 2019",
    },
]

ACHIEVEMENTS = [
    {"title": "80% faster reporting", "detail": "Built a FastAPI report engine that dramatically reduced generation time."},
    {"title": "$1,200/year saved", "detail": "Removed recurring reporting license cost through internal tooling."},
    {"title": "PII-aware data workflows", "detail": "Applied privacy-preserving transformations in cloud analytics pipelines."},
    {"title": "Production automation", "detail": "Built extraction, integration, CI/CD, and authentication workflows."},
    {"title": "Telemetry systems", "detail": "Worked across Kafka, Prometheus, Kubernetes, and monitoring pipelines."},
    {"title": "AI-ready foundation", "detail": "Strong base in structured data pipelines, APIs, and automation for AI products."},
]

CERTIFICATIONS = [
    {
        "title": "Google Professional Data Engineer",
        "issuer": "Recommended next credential",
        "status": "Planned",
        "detail": "Best credential to strengthen your GCP, BigQuery, and data engineering positioning.",
    },
    {
        "title": "FastAPI Production Backend Portfolio",
        "issuer": "Portfolio learning path",
        "status": "In progress",
        "detail": "This site itself can become a proof point for FastAPI, Jinja, SEO, and production deployment.",
    },
]

TESTIMONIALS = [
    {
        "quote": "Anoop quickly turns ambiguous data workflows into dependable engineering systems.",
        "name": "Engineering Manager",
        "role": "Placeholder testimonial",
    },
    {
        "quote": "Strong ownership across scraping, APIs, cloud data, and automation.",
        "name": "Product Lead",
        "role": "Placeholder testimonial",
    },
]

BLOG_POSTS = [
    {
        "slug": "building-pii-aware-etl-pipelines",
        "title": "Building PII-aware ETL pipelines for analytics teams",
        "date": "2026-06-01",
        "excerpt": "A practical outline for extracting, masking, loading, and validating data before it reaches a warehouse.",
        "tags": ["GCP", "BigQuery", "ETL"],
        "body": [
            "A good analytics pipeline does more than move data. It protects sensitive fields, preserves lineage, validates assumptions, and creates warehouse tables that teams can trust.",
            "The strongest pattern is to separate raw ingestion, transformation, masking, and curated publishing. That makes failures easier to debug and makes privacy decisions explicit.",
        ],
    },
    {
        "slug": "scraping-that-survives-change",
        "title": "How to design scraping pipelines that survive website changes",
        "date": "2026-05-18",
        "excerpt": "Selector strategy, browser automation, retries, preprocessing, and API handoff patterns for reliable extraction.",
        "tags": ["Scrapy", "Playwright", "Automation"],
        "body": [
            "Scraping projects fail when they are treated as one-off scripts. Durable pipelines need retries, fallback selectors, clear logs, and preprocessing rules that make downstream APIs predictable.",
            "The browser automation layer should be only one part of the system. Data contracts, monitoring, and clean storage matter just as much.",
        ],
    },
    {
        "slug": "fastapi-reporting-systems",
        "title": "Replacing slow reports with FastAPI services",
        "date": "2026-05-02",
        "excerpt": "How custom internal reporting can cut latency, licensing costs, and repeated manual work.",
        "tags": ["FastAPI", "Python", "Backend"],
        "body": [
            "Internal reporting systems are a great FastAPI use case because the routes can map directly to business workflows.",
            "When the report rules are stable, a Python service can reduce waiting time, automate repeated steps, and remove tool licensing costs.",
        ],
    },
]

DESIGN_SPEC = {
    "palette": [
        {"name": "Paper", "value": "#f7f4ef", "usage": "Light background"},
        {"name": "Ink", "value": "#101418", "usage": "Dark background and primary text"},
        {"name": "Signal Teal", "value": "#1d8a8a", "usage": "Primary action and data accents"},
        {"name": "Ember", "value": "#c67b35", "usage": "Warm achievement and CTA highlights"},
        {"name": "Moss", "value": "#62705a", "usage": "Secondary tags and calm contrast"},
    ],
    "typography": "Inter/system sans for readable body copy, bold display sizing for hero and section headings.",
    "wireframe": (
        "Sticky nav, image-led hero with CTA, trust metrics, narrative bio, skill clusters, stack cloud, timeline, "
        "featured case studies, searchable gallery, credentials, education, achievements, GitHub activity, blog previews, "
        "testimonials, resume CTA, and contact/footer."
    ),
}
