from django.db import models 
from django.contrib.auth.models import AbstractUser


# Create your models here.
class User(AbstractUser):
    USER_TYPE_CHOICE = (
        ('student' , 'Student'),
        ('teacher' , 'Teacher')
    )

    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICE)
    profile_image = models.ImageField(upload_to='profiles/', null=True, blank=True)
    bio = models.TextField(max_length=500, blank=True, null=True)
    #method access
    def __str__(self):
        return f"{self.username} - {self.email}"
    
    def is_teacher(self):
        return self.user_type == 'teacher'
    
    def is_student(self):
        return self.user_type == 'student'