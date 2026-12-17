from django.contrib import admin

# Register your models here.
from .models import Categorie, JocVideo, Platforma, SediuMagazin, EvenimentPromotional, DLC, Dezvoltator, CompaniePartenera

admin.site.register(Categorie)
admin.site.register(JocVideo)
admin.site.register(Platforma)
admin.site.register(SediuMagazin)
admin.site.register(EvenimentPromotional)
admin.site.register(DLC)
admin.site.register(Dezvoltator)
admin.site.register(CompaniePartenera)