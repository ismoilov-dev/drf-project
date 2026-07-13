from django.contrib import admin
from .models import CustomUser

@admin.register(CustomUser)
class Customser(admin.ModelAdmin):
    list_display = ['id', 'username']