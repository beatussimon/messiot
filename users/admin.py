from django.contrib import admin
from .models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
# Register your models here.

admin.site.site_header= "MESSIOT"
admin.site.site_title= "Messaging system for IOT"
admin.site.index_title= "Messaging system for IOT"
@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'first_name', 'last_name')