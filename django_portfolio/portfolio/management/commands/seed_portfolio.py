from django.core.management.base import BaseCommand

from portfolio.models import (
    AboutCard,
    ComparisonItem,
    Credential,
    Education,
    Experience,
    ExperienceHighlight,
    Expertise,
    FeaturedSolution,
    SiteProfile,
    Skill,
    SkillGroup,
    Technology,
    WhyHireItem,
)


class Command(BaseCommand):
    help = "Seed the portfolio with default Victor Chiedu content."

    def handle(self, *args, **options):
        profile, _ = SiteProfile.objects.update_or_create(
            full_name="Kikomu Victor Chiedu",
            defaults={
                "title": "AI Systems Engineer",
                "headline": (
                    "Building AI-powered software that helps businesses automate work, "
                    "streamline operations, and scale faster."
                ),
                "subheadline": (
                    "I specialize in Python, Django, React, AI Agents, Intelligent "
                    "Automation, REST APIs, and enterprise software development."
                ),
                "location": "Nigeria",
                "availability": "Available Worldwide",
                "email": "kikomuvictor32@gmail.com",
                "phone": "+2349031529271",
                "github_url": "https://github.com/softboyvic",
                "linkedin_url": "https://www.linkedin.com/in/kikomu-victor-953aa7254",
                "x_url": "https://victor-chiedu.onrender.com",
                "is_active": True,
            },
        )
        SiteProfile.objects.exclude(pk=profile.pk).update(is_active=False)

        tech_names = [
            ("Python", "Backend"),
            ("Django", "Backend"),
            ("React", "Frontend"),
            ("Next.js", "Frontend"),
            ("JavaScript", "Frontend"),
            ("TypeScript", "Frontend"),
            ("Tailwind CSS", "Frontend"),
            ("Bootstrap", "Frontend"),
            ("PostgreSQL", "Database"),
            ("Redis", "Database"),
            ("Celery", "Backend"),
            ("OpenAI", "AI"),
            ("Gemini", "AI"),
            ("Claude", "AI"),
            ("Prompt Engineering", "AI"),
            ("RAG", "AI"),
            ("AI Agents", "AI"),
            ("Docker", "DevOps"),
            ("Linux", "DevOps"),
            ("Git", "DevOps"),
            ("GitHub Actions", "DevOps"),
            ("Nginx", "DevOps"),
            ("REST APIs", "Backend"),
            ("Business Automation", "Automation"),
        ]
        technologies = {}
        featured = {
            "Python",
            "Django",
            "React",
            "Next.js",
            "PostgreSQL",
            "Redis",
            "Docker",
            "OpenAI",
            "REST APIs",
            "Git",
            "Linux",
            "Tailwind CSS",
            "Celery",
            "TypeScript",
        }
        for order, (name, category) in enumerate(tech_names, start=1):
            technologies[name], _ = Technology.objects.update_or_create(
                name=name,
                defaults={
                    "category": category,
                    "order": order,
                    "is_featured": name in featured,
                },
            )

        about_cards = [
            (
                "01",
                "Business Thinking",
                "I begin by understanding the business challenge before writing code. Every feature should solve a measurable problem.",
            ),
            (
                "02",
                "AI & Automation",
                "I design intelligent automation systems that integrate AI with existing business workflows to improve productivity and reduce manual effort.",
            ),
            (
                "03",
                "Scalable Engineering",
                "I build secure backend systems, modern web applications, REST APIs, and cloud-ready software designed for long-term growth.",
            ),
            (
                "04",
                "Quality Delivery",
                "I value maintainable architecture, documentation, testing, performance, accessibility, and user experience to ensure every solution remains reliable over time.",
            ),
        ]
        for order, (number, title, body) in enumerate(about_cards, start=1):
            AboutCard.objects.update_or_create(
                title=title,
                defaults={"number": number, "body": body, "order": order, "is_active": True},
            )

        expertise_data = [
            ("Backend Engineering", "BE", "Scalable backend architecture, secure APIs, background jobs, authentication, performance, and maintainable business logic.", ["Python", "Django", "REST APIs", "PostgreSQL", "Redis", "Celery"]),
            ("Frontend Engineering", "FE", "Responsive, accessible, high-performance interfaces built for real users and business workflows.", ["React", "Next.js", "JavaScript", "TypeScript", "Tailwind CSS", "Bootstrap"]),
            ("Artificial Intelligence", "AI", "Practical AI systems that connect LLMs to real workflows, tools, databases, and business operations.", ["OpenAI", "Gemini", "Claude", "Prompt Engineering", "RAG", "AI Agents"]),
            ("Cloud & DevOps", "DO", "Deployment-ready applications with clean environments, version control, CI/CD, Linux, and production workflows.", ["Docker", "Linux", "Git", "GitHub Actions", "Nginx"]),
            ("Database & System Design", "DB", "Structured data models, optimized queries, caching, scalable APIs, and architecture designed for growth.", ["PostgreSQL", "Redis", "REST APIs"]),
            ("Business Automation", "BA", "Workflow automation that connects CRMs, emails, WhatsApp, dashboards, and internal tools into one smooth system.", ["Business Automation", "OpenAI", "Django", "REST APIs"]),
        ]
        for order, (title, icon, desc, techs) in enumerate(expertise_data, start=1):
            item, _ = Expertise.objects.update_or_create(
                title=title,
                defaults={"icon_label": icon, "description": desc, "order": order, "is_active": True},
            )
            item.technologies.set([technologies[name] for name in techs if name in technologies])

        solutions = [
            ("TrustFlow AI", "Trust & Verification", "Businesses struggle to verify identities and reduce fraud during customer onboarding.", "An AI-assisted verification platform concept that demonstrates document validation workflows, risk scoring, and secure backend architecture.", ["Python", "Django", "REST APIs", "PostgreSQL"]),
            ("SupportMind AI", "Customer Support Automation", "Support teams spend hours answering repetitive customer questions.", "An AI-powered support workflow demonstrating intelligent routing, automated responses, escalation, and CRM integration.", ["Python", "OpenAI", "Redis", "Django"]),
            ("FinPilot AI", "Finance Automation", "Finance teams manually process invoices and receipts.", "A demonstration platform for extracting financial data, organizing records, and generating insights from uploaded documents.", ["Python", "Django", "PostgreSQL", "OpenAI"]),
            ("PropertyIQ", "Real Estate Intelligence", "Property professionals need faster ways to organize listings and support buyers.", "A portfolio project showing intelligent property search, dashboard reporting, and AI-assisted recommendations.", ["Django", "React", "REST APIs", "PostgreSQL"]),
            ("TalentFlow AI", "Recruitment Automation", "HR teams manually review hundreds of resumes.", "An AI-assisted recruitment workflow that demonstrates resume analysis, candidate ranking, and interview preparation.", ["Python", "OpenAI", "Django", "PostgreSQL"]),
            ("WorkflowOS", "Business Operations", "Companies use disconnected tools that slow productivity.", "A business automation dashboard concept connecting workflows, internal tasks, notifications, and reporting.", ["Python", "Django", "React", "Redis", "Business Automation"]),
        ]
        for order, (title, category, problem, solution, techs) in enumerate(solutions, start=1):
            item, _ = FeaturedSolution.objects.update_or_create(
                title=title,
                defaults={
                    "category": category,
                    "problem": problem,
                    "solution": solution,
                    "order": order,
                    "is_active": True,
                    "case_study_url": None,
                    "github_url": None,
                },
            )
            item.technologies.set([technologies[name] for name in techs if name in technologies])

        experiences = [
            ("2025 — Present", "AI & Software Engineer / Digital Technology Specialist", "Dream Homes By Nebi Limited", "Building and supporting digital systems for real estate operations, including website development, SEO, social media systems, AI-powered marketing assets, property content workflows, and business automation support.", ["Developed and improved digital presence for real estate marketing", "Created AI-assisted content workflows for property promotion", "Supported SEO, website updates, and online visibility", "Designed marketing assets and automation-ready business processes"]),
            ("2023 — Present", "Freelance Full-Stack Developer & AI Automation Builder", "Independent Projects", "Designing and building portfolio-grade software systems focused on backend engineering, web applications, AI agents, automation workflows, dashboards, and business-focused digital products.", ["Built Django-based web applications and backend systems", "Designed AI automation concepts for support, finance, HR, and business operations", "Created responsive interfaces using modern JavaScript and frontend frameworks", "Worked with APIs, databases, authentication, and deployment workflows"]),
            ("Industrial Training", "Network Engineering & Field Support Trainee", "Adzone Company / Wagitel", "Supported telecom network installation and field operations, gaining practical exposure to connectivity infrastructure, troubleshooting, microwave radio systems, tower operations, and technical problem-solving in real environments.", ["Assisted with MTN and Airtel network installation support", "Gained experience with microwave radio and telecom infrastructure", "Learned technical troubleshooting and field engineering discipline", "Developed strong practical problem-solving mindset"]),
            ("2023", "HND Computer Science Graduate", "Delta State Polytechnic", "Completed Higher National Diploma in Computer Science, building a foundation in programming, systems thinking, databases, networking, and software development.", ["Studied computer science fundamentals", "Practiced web development and programming", "Built early technical foundation in software and networking", "Developed interest in full-stack systems and AI-powered platforms"]),
        ]
        for order, (period, role, company, desc, highlights) in enumerate(experiences, start=1):
            exp, _ = Experience.objects.update_or_create(
                role=role,
                company=company,
                defaults={"period": period, "description": desc, "order": order, "is_active": True},
            )
            exp.highlights.all().delete()
            for h_order, text in enumerate(highlights, start=1):
                ExperienceHighlight.objects.create(experience=exp, text=text, order=h_order)

        Education.objects.update_or_create(
            title="Higher National Diploma — Computer Science",
            defaults={
                "institution": "Delta State Polytechnic",
                "year": "2023",
                "description": "Built a foundation in programming, databases, networking, systems analysis, software development, and practical computing.",
                "order": 1,
                "is_active": True,
            },
        )

        credentials = [
            ("AI Engineering & Automation", "Currently Building", "Focused on AI agents, LLM integration, RAG, prompt engineering, workflow automation, and business-focused AI systems."),
            ("Full-Stack Engineering", "Active Practice", "Focused on Python, Django, REST APIs, React, PostgreSQL, Redis, Docker, and scalable software architecture."),
            ("Cloud & Deployment", "Active Practice", "Focused on Linux, Docker, GitHub Actions, Nginx, CI/CD workflows, and deployment-ready applications."),
            ("Product & Business Systems", "Active Practice", "Focused on dashboard design, CRM workflows, real estate technology, automation strategy, SEO, and digital systems."),
        ]
        for order, (title, status, desc) in enumerate(credentials, start=1):
            Credential.objects.update_or_create(
                title=title,
                defaults={"status": status, "description": desc, "order": order, "is_active": True},
            )

        skill_groups = {
            "Backend": ["Python", "Django", "Django REST Framework", "PostgreSQL", "Redis", "Celery", "Authentication", "API Design"],
            "Frontend": ["React", "Next.js", "JavaScript", "TypeScript", "Tailwind CSS", "Bootstrap", "Responsive UI", "Accessibility"],
            "AI & Automation": ["OpenAI API", "Gemini API", "Claude API", "Prompt Engineering", "AI Agents", "RAG", "Workflow Automation", "Business Automation"],
            "Cloud & DevOps": ["Docker", "Linux", "Git", "GitHub Actions", "Nginx", "CI/CD", "Deployment", "Monitoring"],
            "Product & Business": ["System Architecture", "Dashboard Design", "CRM Workflows", "Real Estate Tech", "Digital Marketing", "SEO", "Automation Strategy", "Documentation"],
        }
        for order, (title, skills) in enumerate(skill_groups.items(), start=1):
            group, _ = SkillGroup.objects.update_or_create(
                title=title, defaults={"order": order, "is_active": True}
            )
            group.skills.all().delete()
            for s_order, name in enumerate(skills, start=1):
                Skill.objects.create(skill_group=group, name=name, order=s_order)

        for order, text in enumerate(
            [
                "Focuses mainly on code",
                "Builds isolated features",
                "Waits for exact instructions",
                "Thinks mostly about the tech stack",
                "Delivers screens and pages",
            ],
            start=1,
        ):
            ComparisonItem.objects.update_or_create(
                column_type=ComparisonItem.TYPICAL,
                text=text,
                defaults={"order": order, "is_active": True},
            )
        for order, text in enumerate(
            [
                "Starts with the business problem",
                "Builds connected systems",
                "Thinks through workflow and automation",
                "Uses AI where it creates real value",
                "Delivers software that supports operations",
            ],
            start=1,
        ):
            ComparisonItem.objects.update_or_create(
                column_type=ComparisonItem.VICTOR,
                text=text,
                defaults={"order": order, "is_active": True},
            )

        why_items = [
            ("Business-Aware Engineering", "I design software around real workflows, users, bottlenecks, and measurable business outcomes."),
            ("AI Automation Mindset", "I look for repetitive tasks that can be automated with AI agents, APIs, dashboards, and background workflows."),
            ("Full-Stack Execution", "I can work across backend, frontend, database, API, automation, and deployment layers."),
            ("Remote-Ready Discipline", "I value documentation, communication, clean structure, and maintainable delivery for distributed teams."),
        ]
        for order, (title, desc) in enumerate(why_items, start=1):
            WhyHireItem.objects.update_or_create(
                title=title,
                defaults={"description": desc, "order": order, "is_active": True},
            )

        self.stdout.write(self.style.SUCCESS("Portfolio seed data created."))
