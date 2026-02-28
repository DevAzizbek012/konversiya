from django.contrib import admin
from .models import Center, Course, Group

@admin.register(Center)
class CenterAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'address')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration')

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('course', 'teacher', 'schedule', 'limit', 'is_active')
    list_filter = ('course', 'teacher', 'is_active')
