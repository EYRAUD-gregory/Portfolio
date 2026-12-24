# portfolio/urls.py
from django.contrib.sitemaps.views import sitemap
from django.urls import path
from . import views
from .sitemaps import PagesSitemap

urlpatterns = [
    path('', views.portfolio_view, name='portfolio_view'),
    path('politique-de-confidentialite/', views.privacy_policy, name='privacy_policy'),
    path('mentions-legales/', views.mentions_legales, name='mentions_legales'),
    # Demandés d'office par les robots et les navigateurs
    path('robots.txt', views.robots_txt, name='robots_txt'),
    path('favicon.ico', views.favicon, name='favicon'),
    path('sitemap.xml', sitemap, {'sitemaps': {'pages': PagesSitemap}}, name='sitemap'),
]
