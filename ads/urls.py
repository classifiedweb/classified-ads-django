from django.urls import path
from . import views

urlpatterns = [
    # Search / Home page
    path('', views.search_ads, name='search_ads'),
    
    # Custom company URL (e.g. myweb.lk/abdcompany)
    path('<slug:company_slug>/', views.ad_detail, name='ad_detail'),
]