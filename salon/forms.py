from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.utils import timezone
from .models import AppointmentRequest, Message, Service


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
    service_category = forms.ChoiceField(choices=(), widget=forms.HiddenInput())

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

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        services = Service.objects.filter(is_active=True)
        self.fields["service_category"].choices = [(service.name, service.name) for service in services]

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


class SignUpForm(UserCreationForm):
    username = forms.RegexField(
        regex=r"^[^\W_]+(?: [^\W_]+)*$",
        max_length=150,
        label="Name",
        error_messages={"invalid": "Use letters and numbers only, with spaces between words."},
        widget=forms.TextInput(attrs={"placeholder": "Your name", "autocomplete": "name"}),
    )
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={"placeholder": "you@example.com", "autocomplete": "email"}),
    )

    class Meta:
        model = get_user_model()
        fields = ("username", "email", "password1", "password2")

    def _get_validation_exclusions(self):
        # The signup field accepts normal names with spaces; Django's built-in
        # username validator would reject those during ModelForm validation.
        exclude = super()._get_validation_exclusions()
        if "username" not in exclude:
            exclude.add("username")
        return exclude


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Name or username",
        widget=forms.TextInput(attrs={"placeholder": "Your name", "autocomplete": "username", "autofocus": True}),
    )
    password = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(attrs={"placeholder": "Your password", "autocomplete": "current-password"}),
    )
