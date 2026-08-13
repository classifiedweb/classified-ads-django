from django.urls import path
from . import views

urlpatterns = [
    # The home page with the search bar
    path('', views.search_ads, name='search_ads'),
    
    # The dynamic routing for company pages. 
    # <slug:company_slug> captures the 'abdcompany' part of myweb.lk/abdcompany
    path('<slug:company_slug>/', views.ad_detail, name='ad_detail'),
]