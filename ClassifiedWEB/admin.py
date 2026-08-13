from django.contrib import admin
from .models import CompanyAd

class CompanyAdAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_number', 'created_at')
    # Automatically generates the URL slug as the admin types the company name
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'keywords')

# Registers this setup so it appears in your /admin dashboard
admin.site.register(CompanyAd, CompanyAdAdmin)