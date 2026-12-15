from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views
from .forms import LoginForm

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("booking/", views.booking, name="booking"),
    path("booking/received/<uuid:request_id>/", views.booking_received, name="booking_received"),
    path("team/", views.team, name="team"),
    path("gallery/", views.gallery, name="gallery"),
    path("contact/", views.contact, name="contact"),
    path("login/", LoginView.as_view(template_name="salon/login.html", authentication_form=LoginForm, redirect_authenticated_user=True), name="login"),
    path("signup/", views.signup, name="signup"),
    path("logout/", LogoutView.as_view(next_page="home"), name="logout"),
]
