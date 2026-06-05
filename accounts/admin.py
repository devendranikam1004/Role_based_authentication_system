from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'email',
        'first_name',
        'last_name',
        'role',
        'department',
        'is_verified',
        'is_active',
    )
    list_filter = ('role', 'department', 'is_verified', 'is_active', 'is_staff')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'employee_id')
    ordering = ('username',)

    fieldsets = UserAdmin.fieldsets + (
        (
            'Role profile',
            {
                'fields': (
                    'role',
                    'phone_number',
                    'department',
                    'employee_id',
                    'address',
                    'date_of_birth',
                    'profile_photo',
                    'is_verified',
                )
            },
        ),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            'Role profile',
            {
                'classes': ('wide',),
                'fields': (
                    'email',
                    'first_name',
                    'last_name',
                    'role',
                    'phone_number',
                    'department',
                    'employee_id',
                ),
            },
        ),
    )
