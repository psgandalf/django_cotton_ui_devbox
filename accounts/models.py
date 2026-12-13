from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """Project user model. Same fields as Django's default; extend it here."""
