from datetime import date
from django import forms
from django.core.exceptions import ValidationError

from .models import EvenimentPromotional, JocVideo

def valideaza_incepe_cu_majuscula(valoare):
    text = valoare.strip()
    if text and not text[0].isupper():
        raise ValidationError(
            'Textul trebuie sa inceapa cu litera mare (majuscula).'
        )


def valideaza_fara_caractere_interzise(valoare):
    caractere_interzise = ['<', '>', '{', '}', '@', '#', '$']
    gasite = [ch for ch in caractere_interzise if ch in valoare]
    if gasite:
        raise ValidationError(
            f'Textul contine caractere nepermise: {", ".join(gasite)}.'
        )


def valideaza_minim_cuvinte(valoare):
    cuvinte = [c for c in valoare.strip().split() if c]
    if len(cuvinte) < 4:
        raise ValidationError(
            'Descrierea este prea scurta; introduceti cel putin 4 cuvinte.'
        )

class ContactForm(forms.Form):
    nume = forms.CharField(
        max_length=100,
        label='Nume complet',
        error_messages={
            'required': 'Numele este obligatoriu.',
            'max_length': 'Numele nu poate depasi 100 de caractere.',
        },
    )
    email = forms.EmailField(
        label='Email',
        error_messages={
            'required': 'Adresa de email este obligatorie.',
            'invalid': 'Introduceti o adresa de email valida.',
        },
    )
    confirm_email = forms.EmailField(
        label='Confirmare email',
        error_messages={
            'required': 'Confirmarea adresei de email este obligatorie.',
            'invalid': 'Introduceti o adresa de email valida.',
        },
    )
    mesaj = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 4}),
        label='Mesaj',
        min_length=10,
        error_messages={
            'required': 'Scrieti un mesaj inainte de a trimite formularul.',
            'min_length': 'Mesajul trebuie sa contina cel putin 10 caractere.',
        },
    )

    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        confirm_email = cleaned_data.get('confirm_email')
        if email and confirm_email and email != confirm_email:
            raise forms.ValidationError('Adresele de email nu coincid.')
        return cleaned_data


class InscriereEvenimentForm(forms.Form):
    nume = forms.CharField(
        max_length=100,
        label='Nume participant',
        error_messages={'required': 'Introduceti numele participantului.'},
    )
    email = forms.EmailField(
        label='Email participant',
        error_messages={
            'required': 'Emailul este necesar pentru confirmarea inscrierii.',
            'invalid': 'Introduceti o adresa de email valida.',
        },
    )
    eveniment = forms.ModelChoiceField(
        queryset=EvenimentPromotional.objects.all(),
        label='Eveniment promotional',
        empty_label='Selecteaza un eveniment',
    )


class JocVideoForm(forms.ModelForm):

    titlu = forms.CharField(
        max_length=150,
        label='Titlul jocului video',
        help_text='Introduceti numele oficial al jocului, incepand cu majuscula (fara simboluri speciale).',
        validators=[
            valideaza_incepe_cu_majuscula,
            valideaza_fara_caractere_interzise,
        ],
        error_messages={
            'required': 'Titlul jocului este obligatoriu.',
            'max_length': 'Titlul nu poate depasi 150 de caractere.',
        },
    )
    descriere = forms.CharField(
        label='Descrierea produsului',
        widget=forms.Textarea(attrs={'rows': 4}),
        help_text='Minim 4 cuvinte, fara caractere speciale (<, >, {, }, @, #, $).',
        validators=[
            valideaza_fara_caractere_interzise,
            valideaza_minim_cuvinte,
        ],
        error_messages={
            'required': 'Descrierea jocului este obligatorie.',
        },
    )


    pret_baza_euro = forms.FloatField(
        label='Pret de lista (EUR)',
        help_text='Pretul recomandat in Euro.',
        error_messages={
            'required': 'Pretul in Euro este obligatoriu pentru calcularea pretului final.',
            'invalid': 'Introduceti o valoare numerica valida pentru pretul in Euro (ex: 59.99).',
        },
    )
    curs_euro_ron = forms.FloatField(
        label='Curs valutar aplicat',
        initial=5.0,
        help_text='Cursul de conversie folosit la calculul pretului final in RON.',
        error_messages={
            'required': 'Cursul valutar EUR-RON este obligatoriu.',
            'invalid': 'Introduceti un numar zecimal valid pentru cursul valutar (ex: 4.97).',
        },
    )

    class Meta:
        model = JocVideo
        fields = [
            'titlu',
            'descriere',
            'stoc',
            'data_lansare',
            'rating_pegi',
            'este_editie_limitata',
            'categorie',
            'dezvoltator',
            'platforme',
        ]
        labels = {
            'stoc': 'Cantitate disponibila in stoc',
            'data_lansare': 'Data oficiala de lansare',
            'rating_pegi': 'Clasificare varsta (PEGI)',
            'este_editie_limitata': 'Produs Editie Limitata',
            'categorie': 'Gen / Categorie principala',
            'dezvoltator': 'Studio dezvoltator',
            'platforme': 'Platforme suportate',
        }
        help_texts = {
            'data_lansare': 'Se lasa necompletat daca jocul nu are inca data fixa (TBA).',
            'este_editie_limitata': 'Editiile limitate necesita un pret final de minim 100 RON.',
        }
        widgets = {
            'data_lansare': forms.DateInput(attrs={'type': 'date'}),
        }
        error_messages = {
            'stoc': {
                'required': 'Specificati numarul de bucati disponibile in stoc.',
                'invalid': 'Stocul trebuie sa fie un numar intreg (fara zecimale).',
            },
            'data_lansare': {
                'invalid': 'Introduceti o data calendaristica valida (format ZZ-LL-AAAA).',
            },
            'rating_pegi': {
                'required': 'Selectati o clasificare PEGI.',
                'invalid_choice': 'Clasificarea PEGI selectata nu este valida.',
            },
            'categorie': {
                'required': 'Selectati categoria din care face parte jocul.',
                'invalid_choice': 'Categoria selectata nu exista in baza de date.',
            },
            'dezvoltator': {
                'required': 'Selectati studioul dezvoltator al jocului.',
                'invalid_choice': 'Dezvoltatorul selectat nu exista in baza de date.',
            },
            'platforme': {
                'invalid_choice': 'Una dintre platformele selectate nu este valida.',
                'invalid_list': 'Lista de platforme trimisa nu are un format valid.',
                'invalid_pk_value': 'Una dintre platformele selectate nu exista.',
            },
        }

    def clean_titlu(self):
        titlu = self.cleaned_data.get('titlu', '').strip()
        if 'test' in titlu.lower():
            raise ValidationError(
                'Titlul jocului nu poate contine cuvantul "test".'
            )
        if JocVideo.objects.filter(titlu__iexact=titlu).exists():
            raise ValidationError(
                'Exista deja un joc video cu acest titlu in catalog.'
            )
        return titlu

    def clean_stoc(self):
        stoc = self.cleaned_data.get('stoc')
        if stoc is not None:
            if stoc < 0:
                raise ValidationError(
                    'Stocul nu poate fi negativ.'
                )
            if stoc > 10000:
                raise ValidationError(
                    'Stocul introdus depaseste limita maxima admisa de 10000 de bucati.'
                )
        return stoc

    def clean_pret_baza_euro(self):
        pret_euro = self.cleaned_data.get('pret_baza_euro')
        if pret_euro is not None:
            if pret_euro < 1 or pret_euro > 500:
                raise ValidationError(
                    'Pretul de lista in Euro trebuie sa fie cuprins intre 1 EUR si 500 EUR.'
                )
        return pret_euro

    def clean_curs_euro_ron(self):
        curs = self.cleaned_data.get('curs_euro_ron')
        if curs is not None:
            if curs < 4.0 or curs > 6.0:
                raise ValidationError(
                    'Cursul valutar trebuie sa fie o valoare realista intre 4.00 si 6.00 RON.'
                )
        return curs


    def clean(self):
        cleaned_data = super().clean()

        este_editie_limitata = cleaned_data.get('este_editie_limitata')
        pret_euro = cleaned_data.get('pret_baza_euro')
        curs = cleaned_data.get('curs_euro_ron')
        stoc = cleaned_data.get('stoc')
        data_lansare = cleaned_data.get('data_lansare')


        if este_editie_limitata and pret_euro is not None and curs is not None:
            pret_calculat_ron = round(pret_euro * curs, 2)
            if pret_calculat_ron < 100:
                raise ValidationError(
                    f'Pentru o editie limitata, pretul final calculat ({pret_calculat_ron:.2f} RON) '
                    'trebuie sa fie de cel putin 100 RON.'
                )
            if stoc is not None and stoc > 500:
                raise ValidationError(
                    'O editie limitata nu poate avea un stoc mai mare de 500 de bucati.'
                )


        if stoc is not None and stoc > 0:
            if data_lansare is None or data_lansare > date.today():
                raise ValidationError(
                    'Un joc nelansat (cu data de lansare in viitor sau TBA) trebuie sa aiba stocul egal cu 0.'
                )

        return cleaned_data