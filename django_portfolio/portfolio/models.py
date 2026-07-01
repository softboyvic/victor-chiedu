from django.db import models


class SiteProfile(models.Model):
    full_name = models.CharField(max_length=160)
    title = models.CharField(max_length=160)
    headline = models.TextField()
    subheadline = models.TextField()
    location = models.CharField(max_length=160, blank=True)
    availability = models.CharField(max_length=220, blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    x_url = models.URLField(blank=True)
    resume_file = models.FileField(upload_to="resumes/", blank=True)
    profile_image = models.ImageField(upload_to="profile/", blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-is_active", "full_name"]

    def __str__(self):
        return f"{self.full_name} — {self.title}"


class Technology(models.Model):
    name = models.CharField(max_length=80, unique=True)
    category = models.CharField(max_length=80, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "Technologies"

    def __str__(self):
        return self.name


class AboutCard(models.Model):
    number = models.CharField(max_length=8)
    title = models.CharField(max_length=160)
    body = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "number"]

    def __str__(self):
        return self.title


class Expertise(models.Model):
    title = models.CharField(max_length=160)
    description = models.TextField()
    icon_label = models.CharField(max_length=12, blank=True)
    technologies = models.ManyToManyField(Technology, blank=True, related_name="expertise")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "title"]
        verbose_name_plural = "Expertise"

    def __str__(self):
        return self.title


class FeaturedSolution(models.Model):
    title = models.CharField(max_length=180)
    category = models.CharField(max_length=120)
    problem = models.TextField()
    solution = models.TextField()
    image = models.ImageField(upload_to="solutions/", blank=True)
    technologies = models.ManyToManyField(
        Technology, blank=True, related_name="featured_solutions"
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    case_study_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title


class Experience(models.Model):
    period = models.CharField(max_length=80)
    role = models.CharField(max_length=180)
    company = models.CharField(max_length=180)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "period"]

    def __str__(self):
        return f"{self.role} — {self.company}"


class ExperienceHighlight(models.Model):
    experience = models.ForeignKey(
        Experience, on_delete=models.CASCADE, related_name="highlights"
    )
    text = models.CharField(max_length=240)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.text


class Education(models.Model):
    title = models.CharField(max_length=180)
    institution = models.CharField(max_length=180)
    year = models.CharField(max_length=40)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "year"]

    def __str__(self):
        return f"{self.title} — {self.institution}"


class Credential(models.Model):
    title = models.CharField(max_length=180)
    status = models.CharField(max_length=80)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title


class SkillGroup(models.Model):
    title = models.CharField(max_length=120)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title


class Skill(models.Model):
    skill_group = models.ForeignKey(
        SkillGroup, on_delete=models.CASCADE, related_name="skills"
    )
    name = models.CharField(max_length=100)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return self.name


class WhyHireItem(models.Model):
    title = models.CharField(max_length=160)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "title"]

    def __str__(self):
        return self.title


class ComparisonItem(models.Model):
    TYPICAL = "typical"
    VICTOR = "victor"
    COLUMN_CHOICES = [
        (TYPICAL, "Typical Developer"),
        (VICTOR, "Victor's Approach"),
    ]

    column_type = models.CharField(max_length=20, choices=COLUMN_CHOICES)
    text = models.CharField(max_length=220)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["column_type", "order", "id"]

    def __str__(self):
        return f"{self.get_column_type_display()}: {self.text}"


class ContactMessage(models.Model):
    PROJECT_TYPE_CHOICES = [
        ("remote_job", "Remote Job Opportunity"),
        ("freelance", "Freelance Project"),
        ("contract", "Contract Collaboration"),
        ("ai_automation", "AI Automation Project"),
        ("full_stack", "Full-Stack Development"),
        ("other", "Other"),
    ]
    BUDGET_RANGE_CHOICES = [
        ("not_sure", "Not sure yet"),
        ("under_500", "Under $500"),
        ("500_1000", "$500 - $1,000"),
        ("1000_3000", "$1,000 - $3,000"),
        ("3000_plus", "$3,000+"),
        ("full_time", "Full-time role"),
    ]

    name = models.CharField(max_length=120)
    email = models.EmailField()
    project_type = models.CharField(
        max_length=30, choices=PROJECT_TYPE_CHOICES, default="other"
    )
    budget_range = models.CharField(
        max_length=30, choices=BUDGET_RANGE_CHOICES, default="not_sure"
    )
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} <{self.email}>"
