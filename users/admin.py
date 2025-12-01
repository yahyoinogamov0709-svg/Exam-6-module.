from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

class UserAdmin(BaseUserAdmin):
    list_display = ('phone','fullname','is_admin')
    search_fields = ('phone',)
    ordering = ('phone',)

admin.site.register(User, UserAdmin)
