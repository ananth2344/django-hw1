from django.urls import path
from .views import gallery, contact

urlpatterns = [
    path("gallery/", gallery, name="gallery"),
    path("contact/", contact, name="contact"),
]
