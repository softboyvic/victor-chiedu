from django.contrib import admin

from .models import (
    AboutCard,
    ComparisonItem,
    ContactMessage,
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


@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "title", "email", "is_active")
    list_filter = ("is_active",)
    search_fields = ("full_name", "title", "headline", "email")
    ordering = ("-is_active", "full_name")


@admin.register(Technology)
class TechnologyAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "order", "is_featured")
    list_filter = ("category", "is_featured")
    search_fields = ("name", "category")
    list_editable = ("order", "is_featured")
    ordering = ("order", "name")


@admin.register(AboutCard)
class AboutCardAdmin(admin.ModelAdmin):
    list_display = ("number", "title", "order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "body")
    list_editable = ("order", "is_active")
    ordering = ("order", "number")


@admin.register(Expertise)
class ExpertiseAdmin(admin.ModelAdmin):
    list_display = ("title", "icon_label", "order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "description")
    list_editable = ("order", "is_active")
    filter_horizontal = ("technologies",)
    ordering = ("order", "title")


@admin.register(FeaturedSolution)
class FeaturedSolutionAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "order", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("title", "category", "problem", "solution")
    list_editable = ("order", "is_active")
    filter_horizontal = ("technologies",)
    ordering = ("order", "title")


class ExperienceHighlightInline(admin.TabularInline):
    model = ExperienceHighlight
    extra = 1
    fields = ("text", "order")
    ordering = ("order", "id")


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ("period", "role", "company", "order", "is_active")
    list_filter = ("is_active", "company")
    search_fields = ("period", "role", "company", "description")
    list_editable = ("order", "is_active")
    ordering = ("order", "period")
    inlines = (ExperienceHighlightInline,)


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("title", "institution", "year", "order", "is_active")
    list_filter = ("is_active", "year")
    search_fields = ("title", "institution", "description")
    list_editable = ("order", "is_active")
    ordering = ("order", "year")


@admin.register(Credential)
class CredentialAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "order", "is_active")
    list_filter = ("status", "is_active")
    search_fields = ("title", "status", "description")
    list_editable = ("order", "is_active")
    ordering = ("order", "title")


class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1
    fields = ("name", "order")
    ordering = ("order", "name")


@admin.register(SkillGroup)
class SkillGroupAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title",)
    list_editable = ("order", "is_active")
    ordering = ("order", "title")
    inlines = (SkillInline,)


@admin.register(WhyHireItem)
class WhyHireItemAdmin(admin.ModelAdmin):
    list_display = ("title", "order", "is_active")
    list_filter = ("is_active",)
    search_fields = ("title", "description")
    list_editable = ("order", "is_active")
    ordering = ("order", "title")


@admin.register(ComparisonItem)
class ComparisonItemAdmin(admin.ModelAdmin):
    list_display = ("column_type", "text", "order", "is_active")
    list_filter = ("column_type", "is_active")
    search_fields = ("text",)
    list_editable = ("order", "is_active")
    ordering = ("column_type", "order")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "email",
        "project_type",
        "budget_range",
        "created_at",
        "is_read",
    )
    list_filter = ("project_type", "budget_range", "is_read", "created_at")
    search_fields = ("name", "email", "message")
    readonly_fields = ("created_at",)
    list_editable = ("is_read",)
    ordering = ("-created_at",)
