from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("services/", views.services, name="services"),
    path("booking/", views.booking, name="booking"),
    path("booking/received/<uuid:request_id>/", views.booking_received, name="booking_received"),
    path("team/", views.team, name="team"),
    path("gallery/", views.gallery, name="gallery"),
    path("contact/", views.contact, name="contact"),
]
