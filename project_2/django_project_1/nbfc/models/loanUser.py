from django.db import models
from .loans import LoanDetails

class LoansUser(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    loanId = models.ForeignKey(
        LoanDetails,
        on_delete= models.CASCADE
    )

    def __str__(self):
        return self.name