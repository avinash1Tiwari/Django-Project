from django.contrib import admin
from .models.loans import LoanDetails
from .models.loanUser import LoansUser
# Register your models here.

admin.site.register(LoanDetails)
admin.site.register(LoansUser)
