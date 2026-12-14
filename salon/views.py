from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .forms import ContactForm
from .context_processors import BOOKING_URL

IMG = "salon/images/"

SERVICES = [
    {"name": "Hair Dressing", "image": IMG + "services/hair.jpg",
     "desc": "Relaxers, curly perm, colouring, keratin treatment, cut and style."},
    {"name": "Hair Extensions", "image": IMG + "services/extensions.jpg",
     "desc": "Wig making, sew-ins, wig installation, braiding, men's toupees and alopecia weaves."},
    {"name": "Nails", "image": IMG + "services/nails.jpg",
     "desc": "Gel manicure and pedicure, nail extensions and more."},
    {"name": "Natural Hair", "image": IMG + "services/natural.jpg",
     "desc": "Silk press, twist out, treatments, sisterlocks and dreadlocks."},
    {"name": "Bridal Package", "image": IMG + "services/bridal.jpg",
     "desc": "Hair put-ups, nails and makeup, plus a grooms package."},
    {"name": "Therapeutic Massage", "image": IMG + "services/massage.jpg",
     "desc": "Relax and recharge with a full body therapeutic massage."},
    {"name": "Barbering", "image": IMG + "services/barbering.jpg",
     "desc": "Professional cuts and grooming at our Barberking Barbershop."},
]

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


def signup(request):
    if request.user.is_authenticated:
        return redirect("booking")

    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("booking")

    return render(request, "salon/signup.html", {"form": form})


@login_required(login_url="login")
def booking(request):
    return redirect(BOOKING_URL)

from django.shortcuts import render


def team(request):
    return render(request, "salon/team.html")
