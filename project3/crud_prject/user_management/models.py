from django.db import models

# Create your models here.


class CrudUser(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    address = models.TextField()

    def __str__(self):
        return self.name




class CrudAdditionalDetails(models.Model):
    user = models.OneToOneField(
                                   CrudUser,
                                   on_delete=models.CASCADE,
                                   related_name="additional_details"
                                   )
    father_name = models.CharField(max_length=50)
    pan = models.CharField(max_length=10,null=True,blank=True)
    addhar = models.CharField(max_length=20)


    def __str__(self):
        return self.father_name
    

class LoanDetails(models.Model):
    loanAmount = models.IntegerField()
    loanReqDate = models.DateField()
    user = models.ForeignKey(
        CrudUser,
        on_delete=models.CASCADE
    )
    roi = models.FloatField()
    tenure = models.IntegerField()


    def __str__(self):
        return str(self.loanAmount)
    

from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    salary = models.IntegerField()
    department = models.CharField(max_length=100)

    def __str__(self):
        return self.name