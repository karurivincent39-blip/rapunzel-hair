from django.urls import path
from django.contrib.auth.views import LoginView
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("team/", views.team, name="team"),
    path("gallery/", views.gallery, name="gallery"),
    path("contact/", views.contact, name="contact"),
    path("login/", LoginView.as_view(
        template_name="salon/login.html",
        redirect_authenticated_user=True,
    ), name="login"),
    path("signup/", views.signup, name="signup"),
    path("book/", views.booking, name="booking"),
]
