from django.db import models

class CompanyAd(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField()
    keywords = models.CharField(max_length=255, help_text="Keywords (e.g., 'plumber, colombo')")
    contact_number = models.CharField(max_length=20)
    contact_email = models.EmailField()
    map_location = models.URLField(max_length=2000, blank=True, help_text="Paste Google Maps embed link here")
    
    # NEW IMAGE FIELDS
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    photo = models.ImageField(upload_to='photos/', blank=True, null=True)
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name