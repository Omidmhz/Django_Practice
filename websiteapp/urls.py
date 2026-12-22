from django.urls import path
from .views import index, about,contact

urlpatterns = [
    path("", index, name="home"),
    path("about-us/", about, name="about-us"),
    path("contact-us/", contact, name="contact-us"),
]
