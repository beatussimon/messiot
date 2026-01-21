from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    is_api_user = models.BooleanField(default=False)
    # Additional fields for future extensions

class Permission(models.Model):
    codename = models.CharField(max_length=50, unique=True)  # e.g., "create_device"
    description = models.TextField(blank=True)

    def __str__(self):
        return self.codename

# Update Role model
class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    permissions = models.ManyToManyField(Permission, related_name='roles', blank=True)  # new line

    def __str__(self):
        return self.name

class UserRole(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_roles')
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='role_users')

    class Meta:
        unique_together = ('user', 'role')

    def __str__(self):
        return f"{self.user.username} -> {self.role.name}"
