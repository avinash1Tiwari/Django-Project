from django.urls import path
from .views.user_profile_view import userDetails
from .views.loanDetailsView import LoanDetailsView,LoanDetailViewIndivisual
from .views.empView import get_employee_salary

urlpatterns = [
    path("profile",userDetails),
    path("loan",LoanDetailsView.as_view()),
    path("loan/<int:pk>",LoanDetailViewIndivisual.as_view()),
    path("emp/salary",get_employee_salary)
]