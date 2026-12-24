from django.contrib.sitemaps import Sitemap
from django.urls import reverse


class PagesSitemap(Sitemap):
    """Les pages publiques, pour les moteurs de recherche."""

    def items(self):
        return ['portfolio_view', 'mentions_legales', 'privacy_policy']

    def location(self, item):
        return reverse(item)
