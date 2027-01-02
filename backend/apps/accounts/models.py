from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from django.db import models

username_validator = RegexValidator(
    r"\A[A-Za-z][A-Za-z0-9_.]{2,29}\Z",
    "Use 3-30 characters, starting with a letter: letters, numbers, _ or .",
)
mobile_validator = RegexValidator(
    r"\A[6-9][0-9]{9}\Z", "Enter a 10-digit Indian mobile number."
)


class User(AbstractUser):
    username = models.CharField(max_length=30, unique=True, validators=[username_validator])
    email = models.EmailField(unique=True)
    mobile = models.CharField(
        max_length=10, unique=True, null=True, blank=True, validators=[mobile_validator]
    )
    roll_number = models.CharField(max_length=20, blank=True)

    def normalise(self):
        self.username = self.username.lower()
        self.email = self.email.lower()
        self.mobile = self.mobile or None

    def clean(self):  # runs during form validation
        super().clean()
        self.normalise()

    def save(self, *args, **kwargs):  # covers saves made in code
        self.normalise()
        super().save(*args, **kwargs)