from django.urls import path
from .views import employee_aggregation,UserRegistrationView,UserProfileView


urlpatterns = [
    path('employees/aggregation/', employee_aggregation),
    path('employees/register/',UserRegistrationView.as_view()),
    path('employees/profile/<int:pk>',UserProfileView.as_view())
]