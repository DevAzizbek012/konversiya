from django.db import models
from django.conf import settings

class Center(models.Model):
    name = models.CharField(max_length=255)
    address = models.TextField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name

class Course(models.Model):
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.CharField(max_length=100) # e.g., "3 months"
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

class Group(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='groups')
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, limit_choices_to={'role': 'teacher'}, related_name='teaching_groups')
    schedule = models.CharField(max_length=255) # e.g., "Mon, Wed, Fri 14:00"
    limit = models.IntegerField(default=15)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.course.name} - {self.teacher.username if self.teacher else 'No Teacher'}"
