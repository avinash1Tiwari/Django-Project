from django.urls import path,include
from .views import healtTest,getLoanUser


urlpatterns = [
    path("/test",healtTest),
    path("loans/user",getLoanUser)
]