from django.contrib.sitemaps import GenericSitemap
from django.contrib.sitemaps.views import sitemap
from django.urls import path
from . import views
from .models import EvenimentPromotional, SediuMagazin
from .sitemaps import JocVideoSitemap, PaginiStaticeSitemap
info_evenimente = {
    'queryset': EvenimentPromotional.objects.all(),
    'date_field': 'data_ora_inceput',
}
sitemap_evenimente = GenericSitemap(
    info_evenimente,
    priority=0.7,
    changefreq='weekly',
)

info_sedii = {
    'queryset': SediuMagazin.objects.all(),
}
sitemap_sedii = GenericSitemap(
    info_sedii,
    priority=0.6,
    changefreq='monthly',
)

sitemaps = {
    'jocuri': JocVideoSitemap,
    'evenimente': sitemap_evenimente,
    'sedii': sitemap_sedii,
    'static': PaginiStaticeSitemap,
}


urlpatterns = [
	path("", views.index, name="index"),
	path("info/", views.info, name="info"),
	path("log/", views.log, name="log"),
	path("emails/", views.emails, name="emails"),
	path("pdf/", views.pdf, name="pdf"),
	path("produse/", views.produse, name="produse"),
	path("produse/<int:id_joc>/", views.detalii_joc, name="detalii_joc"),
	path("contact/", views.contact, name="contact"),
	path("cos_virtual/", views.cos_virtual, name="cos_virtual"),
	path("despre/", views.despre, name="despre"),
	path("locatii/", views.locatii, name="locatii"),
	path("locatii/<int:id_sediu>/", views.detalii_sediu, name="detalii_sediu"),
	path("evenimente/", views.evenimente, name="evenimente"),
	path("evenimente/<int:id_eveniment>/", views.detalii_eveniment, name="detalii_eveniment"),
	path("produse/adauga/", views.adauga_joc, name="adauga_joc"),
	path("inregistrare/", views.inregistrare_view, name="inregistrare"),
	path("login/", views.login_view, name="login"),
	path("logout/", views.logout_view, name="logout"),
	path("profil/", views.profil_view, name="profil"),
	path("profil/editeaza/", views.editeaza_profil_view, name="editeaza_profil"),
	path("profil/schimba-parola/", views.schimba_parola_view, name="schimba_parola"),
	path("interzis/", views.interzis_view, name="interzis"),
	path("sitemap.xml",sitemap,{"sitemaps": sitemaps},name="django.contrib.sitemaps.views.sitemap",),
	
]
