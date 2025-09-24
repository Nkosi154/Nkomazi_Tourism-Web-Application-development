from django.contrib.auth.models import User
from django.db import models

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15)
    role = models.CharField(max_length=20, choices=[('tourist', 'Tourist'), ('host', 'Host'), ('guide', 'Guide')])

    def __str__(self):
        return f"{self.user.username} - {self.role}"
