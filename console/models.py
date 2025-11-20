from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.core.exceptions import ValidationError
from django.utils import timezone

class User(AbstractUser):
    # Verify the Egyptian phone number (starts with 01 followed by 0, 1, 2, 5 then 8 digits)
    egyptian_phone_validator = RegexValidator(
        regex=r'^01[0125][0-9]{8}$',
        message="Phone number must be a valid Egyptian mobile number starting with 01."
    )
    
    email = models.EmailField(unique=True)
    mobile_phone = models.CharField(validators=[egyptian_phone_validator], max_length=11)

    # We will make email the login method instead of username
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name', 'mobile_phone']

    def __str__(self):
        return self.email

class Project(models.Model):
    title = models.CharField(max_length=100)
    details = models.TextField()
    total_target = models.DecimalField(max_digits=10, decimal_places=2)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects')
    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        # Basic verification (will also be confirmed in Serializer)
        if self.start_time and self.end_time and self.start_time >= self.end_time:
            raise ValidationError("End time must be after start time.")

    def __str__(self):
        return self.title