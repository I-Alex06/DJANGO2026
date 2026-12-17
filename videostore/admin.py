from django.contrib import admin

# Register your models here.
from .models import Categorie, JocVideo, Platforma, SediuMagazin, EvenimentPromotional, DLC, Dezvoltator, CompaniePartenera

import csv
import json
from django.contrib import admin
from django.db.models import F
from django.http import HttpResponse
from django.utils.html import format_html


admin.site.site_title = 'Administrare Videostore'
admin.site.site_header = 'Panou Administrare Videostore'
admin.site.index_title = 'Administrare Magazin'
admin.site.site_url = '/videostore/'


@admin.action(description='Exporta jocurile selectate in fisier CSV')
def exporta_jocuri_csv(modeladmin, request, queryset):
    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="jocuri_selectate.csv"'

    writer = csv.writer(response)
    writer.writerow(['ID', 'Titlu', 'Pret (RON)', 'Stoc', 'Rating PEGI', 'Categorie', 'Dezvoltator'])
    for joc in queryset.select_related('categorie', 'dezvoltator'):
        writer.writerow([
            joc.id_joc,
            joc.titlu,
            joc.pret,
            joc.stoc,
            joc.rating_pegi,
            joc.categorie.nume,
            joc.dezvoltator.nume,
        ])
    return response


@admin.action(description='Exporta jocurile selectate in fisier JSON')
def exporta_jocuri_json(modeladmin, request, queryset):
    date = [
        {
            'id_joc': joc.id_joc,
            'titlu': joc.titlu,
            'pret': joc.pret,
            'stoc': joc.stoc,
            'rating_pegi': joc.rating_pegi,
            'este_editie_limitata': joc.este_editie_limitata,
            'categorie': joc.categorie.nume,
            'dezvoltator': joc.dezvoltator.nume,
        }
        for joc in queryset.select_related('categorie', 'dezvoltator')
    ]
    response = HttpResponse(
        json.dumps(date, indent=2, ensure_ascii=False),
        content_type='application/json; charset=utf-8',
    )
    response['Content-Disposition'] = 'attachment; filename="jocuri_selectate.json"'
    return response


@admin.action(description='Adauga 10 bucati in stoc pentru jocurile selectate')
def reaprovizioneaza_stoc(modeladmin, request, queryset):
    nr_actualizate = queryset.update(stoc=F('stoc') + 10)
    modeladmin.message_user(
        request,
        f'Stocul a fost suplimentat cu +10 bucati pentru {nr_actualizate} jocuri.',
    )


@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('prioritate_afisare', 'nume', 'culoare_formatata', 'sigla')
    search_fields = ('nume', 'descriere')
    search_help_text = 'Cauta categorii dupa nume sau dupa cuvinte din descriere.'
    ordering = ('prioritate_afisare',)

    @admin.display(description='Culoare categorie', ordering='culoare')
    def culoare_formatata(self, obj):
        if not obj.culoare:
            return '-'
        return format_html(
            '<span style="color: {}; font-weight: bold; font-style: italic;">{}</span>',
            obj.culoare,
            obj.culoare,
        )


@admin.register(Dezvoltator)
class DezvoltatorAdmin(admin.ModelAdmin):
    list_display = ('nume', 'tara_origine', 'an_infiintare', 'site_web')
    search_fields = ('nume', 'tara_origine')
    search_help_text = 'Cauta studiouri dezvoltatoare dupa nume sau tara de origine.'
    list_filter = ('tara_origine',)
    fieldsets = (
        ('Date obligatorii', {
            'fields': ('nume', 'tara_origine'),
        }),
        ('Informatii optionale', {
            'classes': ('collapse',),
            'fields': ('an_infiintare', 'site_web'),
        }),
    )


@admin.register(CompaniePartenera)
class CompanieParteneraAdmin(admin.ModelAdmin):
    list_display = ('nume', 'tip_parteneriat', 'tara_sediu', 'email_contact')
    search_fields = ('nume', 'email_contact')
    search_help_text = 'Cauta companii partenere dupa nume sau adresa de email.'
    list_filter = ('tip_parteneriat', 'tara_sediu')


@admin.register(Platforma)
class PlatformaAdmin(admin.ModelAdmin):
    list_display = ('nume', 'producator', 'tip_suport', 'este_activa')
    search_fields = ('nume', 'producator')
    search_help_text = 'Cauta platforme dupa nume (ex: PS5, PC) sau producator (ex: Sony).'
    list_filter = ('tip_suport', 'este_activa')


@admin.register(JocVideo)
class JocVideoAdmin(admin.ModelAdmin):
    #Oridine diferita de models.py
    list_display = (
        'titlu',
        'pret_formatat',
        'stoc',
        'rating_pegi',
        'categorie',
        'info_dezvoltator',
        'data_lansare',
        'este_editie_limitata',
    )
    ordering = ('-pret',)
    list_per_page = 5
    list_filter = ('categorie', 'rating_pegi', 'este_editie_limitata', 'dezvoltator')
    search_fields = ('titlu', 'descriere')
    search_help_text = 'Cauta jocuri video dupa titlu sau dupa cuvinte cheie din descriere.'
    actions = [exporta_jocuri_csv, exporta_jocuri_json, reaprovizioneaza_stoc]

    fieldsets = (
        ('Informatii de baza', {
            'fields': ('titlu', 'descriere', 'categorie', 'dezvoltator'),
        }),
        ('Pret, stoc si clasificare', {
            'fields': ('pret', 'stoc', 'rating_pegi'),
        }),
        ('Detalii optionale si distributie', {
            'classes': ('collapse',),
            'fields': (
                'data_lansare',
                'este_editie_limitata',
                'limbi_disponibile',
                'platforme',
                'parteneri',
            ),
        }),
    )


    @admin.display(description='Dezvoltator (tara)', ordering='dezvoltator__nume')
    def info_dezvoltator(self, obj):
        return f'{obj.dezvoltator.nume} ({obj.dezvoltator.tara_origine})'


    @admin.display(description='Pret', ordering='pret')
    def pret_formatat(self, obj):
        culoare = "#b71b1b" if obj.este_editie_limitata else "#0b6cdc"
        return format_html(
            '<span style="color: {}; font-weight: bold; font-style: italic;">{} RON</span>',
            culoare,
            f'{obj.pret:.2f}',
        )


@admin.register(DLC)
class DLCAdmin(admin.ModelAdmin):
    list_display = ('titlu', 'nr_expansiune', 'info_joc_baza', 'pret_suplimentar', 'dimensiune_gb')
    search_fields = ('titlu', 'joc__titlu')
    search_help_text = 'Cauta DLC-uri dupa titlul expansiunii sau titlul jocului de baza.'
    list_filter = ('joc',)

    @admin.display(description='Joc de baza (pret)', ordering='joc__titlu')
    def info_joc_baza(self, obj):
        return f'{obj.joc.titlu} ({obj.joc.pret:.2f} RON)'


@admin.register(SediuMagazin)
class SediuMagazinAdmin(admin.ModelAdmin):
    list_display = ('nume_sediu', 'adresa_completa', 'telefon_contact', 'are_zona_testare')
    search_fields = ('nume_sediu', 'adresa_completa')
    search_help_text = 'Cauta sedii ale magazinului dupa nume sau adresa completa.'
    list_filter = ('are_zona_testare',)


@admin.register(EvenimentPromotional)
class EvenimentPromotionalAdmin(admin.ModelAdmin):
    list_display = ('titlu', 'tip_eveniment', 'data_ora_inceput', 'info_sediu')
    search_fields = ('titlu', 'descriere')
    search_help_text = 'Cauta evenimente promotionale dupa titlu sau descriere.'
    list_filter = ('tip_eveniment', 'sediu')

    @admin.display(description='Sediu (adresa)', ordering='sediu__nume_sediu')
    def info_sediu(self, obj):
        if obj.sediu:
            return f'{obj.sediu.nume_sediu} - {obj.sediu.adresa_completa}'
        return 'Online (fara sediu fizic)'
