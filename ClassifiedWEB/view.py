from django.shortcuts import render, get_object_or_404
from .models import CompanyAd

def search_ads(request):
    # This view will handle your search page
    query = request.GET.get('q')
    if query:
        # Searches for ads where the keywords contain the search query
        ads = CompanyAd.objects.filter(keywords__icontains=query)
    else:
        ads = CompanyAd.objects.all()
        
    return render(request, 'home.html', {'ads': ads, 'query': query})

def ad_detail(request, company_slug):
    # This view handles the custom company URLs
    # It looks for a company matching the slug in the URL, or returns a 404 Not Found error
    company = get_object_or_404(CompanyAd, slug=company_slug)
    
    # It passes that specific company data to your HTML file
    return render(request, 'detail.html', {'company': company})