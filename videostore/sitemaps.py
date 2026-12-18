from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from .models import JocVideo


class JocVideoSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return JocVideo.objects.all()

    def lastmod(self, obj):
        return obj.data_lansare


class PaginiStaticeSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return ['index', 'despre', 'contact', 'produse', 'locatii', 'evenimente']

    def location(self, item):
        return reverse(item)
