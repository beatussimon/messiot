from django.db import models
from django.contrib.auth.models import AbstractUser

class RbacUser(AbstractUser):
    is_api_user= models.BooleanField(default=False)