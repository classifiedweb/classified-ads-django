from django.shortcuts import render, get_object_or_404
from .models import CompanyAd

def search_ads(request):
    # Gets the search word typed into the search bar
    query = request.GET.get('q', '')
    
    if query:
        # Searches for matching keywords or company names
        ads = CompanyAd.objects.filter(keywords__icontains=query) | CompanyAd.objects.filter(name__icontains=query)
    else:
        ads = CompanyAd.objects.all()
        
    return render(request, 'home.html', {'ads': ads, 'query': query})

def ad_detail(request, company_slug):
    # Fetch company by slug (e.g. 'abdcompany') or return 404
    company = get_object_or_404(CompanyAd, slug=company_slug)
    return render(request, 'detail.html', {'company': company})