from django.urls import path
from . import views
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
	path("evenimente/", views.evenimente, name="evenimente"),
	path("produse/adauga/", views.adauga_joc, name="adauga_joc"),
	
	
]
