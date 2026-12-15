from django.shortcuts import render

# Create your views here.
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils import timezone
from .forms import AppointmentRequestForm, ContactForm, SignUpForm
from .models import AppointmentRequest
from .catalog import SERVICES

IMG = "salon/images/"

TEAM = [
    {"name": "Farouk Jannedy", "role": "International Stylist / Instructor", "image": IMG + "team/farouk.jpg"},
    {"name": "Jayne", "role": "International Stylist", "image": IMG + "team/jayne.jpg"},
    {"name": "Liz", "role": "International Hairstylist / Co-ordinator", "image": IMG + "team/liz.jpg"},
    {"name": "Carolyne Kaitoro", "role": "Hair Extension Expert", "image": IMG + "team/carolyne.jpg"},
]

SPACES = [
    {"label": "Consultation Room", "image": IMG + "spaces/consultation.jpg"},
    {"label": "Private Room for Muslim Clients", "image": IMG + "spaces/private-room.jpg"},
    {"label": "Corporate Client Space", "image": IMG + "spaces/corporate.jpg"},
    {"label": "Ample Waiting Space", "image": IMG + "spaces/waiting.jpg"},
]

ACHIEVEMENTS = [
    "Over 20 years of experience as a professional hairstylist",
    "Professional training in America",
    "Styling for media personalities, politicians and business leaders",
    "Local and international fashion shows",
    "Wedding and bridal hairstyling",
    "Commercials, TV, movies and billboards",
    "Corporate looks for professional companies",
    "Own line of human hair wigs, weaves, frontals and closures",
]

GALLERY = [IMG + f"gallery/g{i}.jpg" for i in range(1, 13)]
VIDEOS = [f"salon/videos/v{i}.mp4" for i in range(1, 4)]


def home(request):
    return render(request, "salon/home.html", {
        "services": SERVICES, "team": TEAM, "spaces": SPACES,
        "achievements": ACHIEVEMENTS, "videos": VIDEOS,
    })


def about(request):
    return render(request, "salon/about.html", {"achievements": ACHIEVEMENTS, "spaces": SPACES})


def services(request):
    return render(request, "salon/services.html", {"services": SERVICES})


@login_required(login_url="login")
def booking(request):
    if request.method == "POST":
        form = AppointmentRequestForm(request.POST)
        if form.is_valid():
            appointment = form.save()
            return redirect("booking_received", request_id=appointment.request_id)
    else:
        form = AppointmentRequestForm()

    form.fields["preferred_date"].widget.attrs["min"] = timezone.localdate().isoformat()
    return render(request, "salon/booking.html", {
        "services": SERVICES,
        "form": form,
        "today": timezone.localdate(),
    })


def signup(request):
    if request.user.is_authenticated:
        return redirect("booking")

    next_url = request.POST.get("next") or request.GET.get("next", "")
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        auth_login(request, user)
        if url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
            return redirect(next_url)
        return redirect("booking")

    return render(request, "salon/signup.html", {"form": form, "next": next_url})


def booking_received(request, request_id):
    appointment = get_object_or_404(AppointmentRequest, request_id=request_id)
    return render(request, "salon/booking_received.html", {"appointment": appointment})


def team(request):
    return render(request, "salon/team.html", {"team": TEAM})


def gallery(request):
    return render(request, "salon/gallery.html", {"gallery": GALLERY, "videos": VIDEOS})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you! We will get back to you soon.")
            return redirect("contact")
    else:
        form = ContactForm()
    return render(request, "salon/contact.html", {"form": form})

from django.shortcuts import render


def team(request):
    return render(request, "salon/team.html")
