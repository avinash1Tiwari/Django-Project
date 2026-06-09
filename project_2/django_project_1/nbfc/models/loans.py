from django.db import models

class LoanDetails(models.Model):
    loanAmount = models.IntegerField()
    requestDate = models.DateField()
    remarks = models.CharField(max_length=100)

    def __str__(self):
        return f"loan_details : {self.loanAmount}"
