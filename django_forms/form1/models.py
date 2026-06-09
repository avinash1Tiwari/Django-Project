from django.db import models
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError


# File size validator
def validate_file_size(file):

    max_size = 25 * 1024 * 1024   # 25 MB

    if file.size > max_size:
        raise ValidationError("File size should not exceed 25 MB.")


class Student(models.Model):

    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
    )

    STATE_CHOICES = (
        ('UP', 'Uttar Pradesh'),
        ('DL', 'Delhi'),
        ('MH', 'Maharashtra'),
        ('RJ', 'Rajasthan'),
        ('PB', 'Punjab'),
        ('HR', 'Haryana'),
        ('BR', 'Bihar'),
        ('WB', 'West Bengal'),
    )

    name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)

    age = models.IntegerField()

    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES
    )

    state = models.CharField(
        max_length=50,
        choices=STATE_CHOICES
    )

    city = models.CharField(max_length=100)

    # Pincode field with validation
    pincode = models.CharField(
        max_length=6,
        validators=[
            RegexValidator(
                regex=r'^\d{6}$',
                message='Pincode must contain exactly 6 digits.'
            )
        ],
        help_text="Enter a valid 6-digit pincode"
    )

    # File upload field
    document = models.FileField(
        upload_to='documents/',
        validators=[validate_file_size]
    )

    is_registered = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name