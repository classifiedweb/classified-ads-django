from django.db import models

class CompanyAd(models.Model):
    name = models.CharField(max_length=200)
    # The slug field creates the custom URL (e.g., 'abdcompany'). unique=True ensures no duplicates.
    slug = models.SlugField(max_length=200, unique=True)
    
    description = models.TextField()
    keywords = models.CharField(max_length=255, help_text="Keywords for the search engine (e.g., 'plumber, colombo, cheap')")
    
    contact_number = models.CharField(max_length=20)
    contact_email = models.EmailField()
    map_location = models.URLField(blank=True, help_text="Paste Google Maps embed link here")
    
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name