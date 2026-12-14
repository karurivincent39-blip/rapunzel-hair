from django.urls import path, reverse
from django.contrib.auth.views import LoginView
from . import views


class BookingLoginView(LoginView):
    template_name = "salon/login.html"
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse("booking")


urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("team/", views.team, name="team"),
    path("gallery/", views.gallery, name="gallery"),
    path("contact/", views.contact, name="contact"),
    path("login/", BookingLoginView.as_view(), name="login"),
    path("signup/", views.signup, name="signup"),
    path("book/", views.booking, name="booking"),
]
