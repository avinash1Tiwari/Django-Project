from django.urls import path
from .views import testApp,renderForm

urlpatterns = [
    path('test/',testApp),
    path('fill/',renderForm),
]