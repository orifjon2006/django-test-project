from django.urls import path, include

from .views import dashboard, about, category, contact

urlpatterns = [
    path('', dashboard, name="dashboard"),
    path('about/', about, name="about"),
    path('category/', category, name="category"),
    path('contact/', contact, name="contact")

]