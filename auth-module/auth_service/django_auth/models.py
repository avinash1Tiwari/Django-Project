from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager


# User Manager
class AuthUsermanager(BaseUserManager):

    def create_user(self, email, name, tc, password=None):

        if not email:
            raise ValueError('User must have an email address')

        user = self.model(
            email=self.normalize_email(email),
            name=name,
            tc=tc,
        )

        user.set_password(password)

        user.save(using=self._db)

        return user


    def create_superuser(self, email, name, tc, password=None):

        user = self.create_user(
            email=email,
            name=name,
            tc=tc,
            password=password,
        )

        user.is_admin = True

        user.save(using=self._db)

        return user



# Create your models here.
class AuthUser(AbstractBaseUser):

    email = models.EmailField(
        verbose_name='Email',
        max_length=255,
        unique=True
    )

    name = models.CharField(max_length=100)

    tc = models.BooleanField()

    date_of_birth = models.DateField(null=True, blank=True)

    is_active = models.BooleanField(default=True)

    is_admin = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    objects = AuthUsermanager()

    USERNAME_FIELD = 'email'

    REQUIRED_FIELDS = ['name', 'tc']

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        return self.is_admin

    def has_module_perms(self, app_label):
        return True

    @property
    def is_staff(self):
        return self.is_admin



class Employee(models.Model):
    name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    salary = models.IntegerField()
    age = models.IntegerField()

    def __str__(self):
        return self.name