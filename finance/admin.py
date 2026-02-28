from django.contrib import admin
from .models import Enrollment, Payment

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'group', 'status', 'date_joined')
    list_filter = ('status', 'group')
    search_fields = ('student__user__username', 'group__course__name')

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('enrollment', 'amount', 'month', 'date_paid', 'debt')
    list_filter = ('month',)
    search_fields = ('enrollment__student__user__username',)
