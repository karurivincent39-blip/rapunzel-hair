from django import forms
from django.utils import timezone
from .catalog import SERVICES
from .models import AppointmentRequest, Message


class ContactForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ["name", "email", "phone", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "email": forms.EmailInput(attrs={"placeholder": "Your email"}),
            "phone": forms.TextInput(attrs={"placeholder": "Phone (optional)"}),
            "message": forms.Textarea(attrs={"placeholder": "How can we help?", "rows": 5}),
        }


class AppointmentRequestForm(forms.ModelForm):
    service_category = forms.ChoiceField(
        choices=[("", "Choose a service category"), *[(item["name"], item["name"]) for item in SERVICES]],
        widget=forms.HiddenInput(),
    )

    class Meta:
        model = AppointmentRequest
        fields = [
            "service_category", "requested_service", "preferred_date", "preferred_time",
            "name", "phone", "email", "notes",
        ]
        widgets = {
            "requested_service": forms.TextInput(attrs={"placeholder": "For example: wig installation"}),
            "preferred_date": forms.DateInput(attrs={"type": "date"}),
            "preferred_time": forms.TimeInput(attrs={"type": "time"}),
            "name": forms.TextInput(attrs={"placeholder": "Your name", "autocomplete": "name"}),
            "phone": forms.TextInput(attrs={"placeholder": "+254…", "autocomplete": "tel", "inputmode": "tel"}),
            "email": forms.EmailInput(attrs={"placeholder": "you@example.com", "autocomplete": "email"}),
            "notes": forms.Textarea(attrs={"placeholder": "Anything else the salon should know? (optional)", "rows": 3}),
        }

    def clean_preferred_date(self):
        preferred_date = self.cleaned_data["preferred_date"]
        if preferred_date < timezone.localdate():
            raise forms.ValidationError("Choose today or a future date.")
        return preferred_date

    def clean(self):
        cleaned_data = super().clean()
        date = cleaned_data.get("preferred_date")
        time = cleaned_data.get("preferred_time")
        if date == timezone.localdate() and time:
            now = timezone.localtime().time().replace(tzinfo=None)
            if time <= now:
                self.add_error("preferred_time", "Choose a later time, or select a future date.")
        return cleaned_data
