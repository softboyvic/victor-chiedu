from types import SimpleNamespace

from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm
from .models import (
    AboutCard,
    ComparisonItem,
    Credential,
    Education,
    Experience,
    Expertise,
    FeaturedSolution,
    SiteProfile,
    SkillGroup,
    Technology,
    WhyHireItem,
)


def _default_profile():
    return SimpleNamespace(
        full_name="Kikomu Victor Chiedu",
        title="AI Systems Engineer",
        headline=(
            "Building AI-powered software that helps businesses automate work, "
            "streamline operations, and scale faster."
        ),
        subheadline=(
            "I specialize in Python, Django, React, AI Agents, Intelligent "
            "Automation, REST APIs, and enterprise software development."
        ),
        location="Nigeria",
        availability="Available Worldwide",
        email="kikomuvictor32@gmail.com",
        phone="+2349031529271",
        github_url="https://github.com/softboyvic",
        linkedin_url="https://www.linkedin.com/in/kikomu-victor-953aa7254",
        x_url="https://victor-chiedu.onrender.com",
        resume_file=None,
        profile_image=None,
    )


def portfolio_context(contact_form=None):
    profile = SiteProfile.objects.filter(is_active=True).first() or _default_profile()
    experiences = Experience.objects.filter(is_active=True).prefetch_related("highlights")
    expertise = Expertise.objects.filter(is_active=True).prefetch_related("technologies")
    featured_solutions = FeaturedSolution.objects.filter(is_active=True).prefetch_related(
        "technologies"
    )
    skill_groups = SkillGroup.objects.filter(is_active=True).prefetch_related("skills")

    return {
        "profile": profile,
        "featured_technologies": Technology.objects.filter(is_featured=True),
        "about_cards": AboutCard.objects.filter(is_active=True),
        "expertise_cards": expertise,
        "featured_solutions": featured_solutions,
        "experiences": experiences,
        "education_items": Education.objects.filter(is_active=True),
        "credentials": Credential.objects.filter(is_active=True),
        "skill_groups": skill_groups,
        "comparison_typical": ComparisonItem.objects.filter(
            is_active=True, column_type=ComparisonItem.TYPICAL
        ),
        "comparison_victor": ComparisonItem.objects.filter(
            is_active=True, column_type=ComparisonItem.VICTOR
        ),
        "why_hire_items": WhyHireItem.objects.filter(is_active=True),
        "contact_form": contact_form or ContactForm(),
    }


def home(request):
    return render(request, "portfolio/index.html", portfolio_context())


def index(request):
    return home(request)


def contact(request):
    if request.method != "POST":
        return redirect("home")

    form = ContactForm(request.POST)
    if form.is_valid():
        form.save()
        messages.success(
            request, "Thanks — your message has been sent. I'll reply by email."
        )
        return redirect("/#contact")

    messages.error(request, "Something went wrong — please check the form and try again.")
    return render(request, "portfolio/index.html", portfolio_context(contact_form=form))
