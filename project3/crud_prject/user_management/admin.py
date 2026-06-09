from django.contrib import admin
from .models import CrudAdditionalDetails,CrudUser,LoanDetails,Employee
# Register your models here.


admin.site.register(CrudUser)
admin.site.register(CrudAdditionalDetails)
admin.site.register(LoanDetails)
admin.site.register(Employee)