from django.contrib import admin
from .models import CompanyAd

class CompanyAdAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_number', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'keywords')

admin.site.register(CompanyAd, CompanyAdAdmin)