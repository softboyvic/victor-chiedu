from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "project_type", "budget_range", "message"]
        widgets = {
            "name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Your name",
                    "id": "name",
                }
            ),
            "email": forms.EmailInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "you@example.com",
                    "id": "email",
                }
            ),
            "project_type": forms.Select(
                attrs={"class": "form-control", "id": "project_type"}
            ),
            "budget_range": forms.Select(
                attrs={"class": "form-control", "id": "budget_range"}
            ),
            "message": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "placeholder": "Tell me about the role, project, or business problem",
                    "rows": 5,
                    "id": "message",
                }
            ),
        }
