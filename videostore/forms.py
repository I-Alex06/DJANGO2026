from datetime import date
from django import forms
import re
from django.core.exceptions import ValidationError
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

from .models import EvenimentPromotional, JocVideo, Utilizator, Profil

def _valideaza_telefon(telefon):
    telefon_curat = telefon.strip().replace(' ', '').replace('-', '')
    if not re.fullmatch(r'^\+?\d{10,15}$', telefon_curat):
        raise ValidationError(
            'Telefonul trebuie sa contina intre 10 si 15 cifre (optional prefix +).'
        )
    return telefon_curat


def _valideaza_tara_sau_judet(valoare, denumire):
    text = valoare.strip()
    if len(text) < 2:
        raise ValidationError(f'{denumire} trebuie sa contina cel putin 2 caractere.')
    if not re.fullmatch(r'^[A-Za-z -]+$', text):
        raise ValidationError(f'{denumire} poate contine doar litere, spatii si cratime.')
    if not text[0].isupper():
        raise ValidationError(f'{denumire} trebuie sa inceapa cu litera mare.')
    return text


def _valideaza_data_nasterii(data_n):
    if data_n is None:
        return None
    azi = date.today()
    if data_n >= azi:
        raise ValidationError('Data nasterii trebuie sa fie in trecut.')
    varsta = azi.year - data_n.year - ((azi.month, azi.day) < (data_n.month, data_n.day))
    if varsta < 13:
        raise ValidationError('Utilizatorul trebuie sa aiba cel putin 13 ani.')
    if data_n.year < 1900:
        raise ValidationError('Introduceti un an al nasterii valid (dupa 1900).')
    return data_n


def _valideaza_nickname_utilizator(nickname):
    if not nickname:
        return nickname
    text = nickname.strip()
    if len(text) < 3:
        raise ValidationError('Nickname-ul trebuie sa aiba minim 3 caractere.')
    if not re.fullmatch(r'^[A-Za-z0-9_]+$', text):
        raise ValidationError('Nickname-ul poate contine doar litere, cifre si underscore _ .')
    return text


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


class InregistrareForm(UserCreationForm):
    first_name = forms.CharField(
        max_length=150,
        required=True,
        label='Prenume',
    )
    last_name = forms.CharField(
        max_length=150,
        required=True,
        label='Nume de familie',
    )
    email = forms.EmailField(
        required=True,
        label='Adresa de email',
    )
    avatar = forms.ImageField(
        required=False,
        label='Avatar (optional)',
    )
    bio = forms.CharField(
        required=False,
        label='Bio / Descriere (optional)',
        widget=forms.Textarea(attrs={'rows': 3}),
    )
    newsletter_activ = forms.BooleanField(
        required=False,
        initial=False,
        label='Abonare newsletter (optional)',
    )

    class Meta:
        model = Utilizator
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
            'telefon',
            'tara',
            'judet',
            'nickname',
            'data_nasterii',
            'password1',
            'password2',
        )
        labels = {
            'username': 'Nume utilizator (username)',
            'telefon': 'Telefon',
            'tara': 'Tara',
            'judet': 'Judet',
            'nickname': 'Nickname (optional)',
            'data_nasterii': 'Data nasterii (optional)',
        }
        help_texts = {
            'nickname': 'Daca completezi atat Nickname cat si Data nasterii, se creeaza automat si profilul tau.',
            'data_nasterii': 'Folosita impreuna cu Nickname pentru crearea profilului.',
        }
        widgets = {
            'data_nasterii': forms.DateInput(format='%d-%m-%Y', attrs={'type': 'date'}),
        }

    def clean_telefon(self):
        return _valideaza_telefon(self.cleaned_data.get('telefon', ''))

    def clean_tara(self):
        return _valideaza_tara_sau_judet(self.cleaned_data.get('tara', ''), 'Tara')

    def clean_judet(self):
        return _valideaza_tara_sau_judet(self.cleaned_data.get('judet', ''), 'Judetul')

    def clean_nickname(self):
        return _valideaza_nickname_utilizator(self.cleaned_data.get('nickname'))

    def clean_data_nasterii(self):
        return _valideaza_data_nasterii(self.cleaned_data.get('data_nasterii'))

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if Utilizator.objects.filter(email__iexact=email).exists():
            raise ValidationError('Exista deja un cont inregistrat cu aceasta adresa de email.')
        return email

    def _are_campuri_extra_profil(self):
        cd = self.cleaned_data
        return any([
            cd.get('avatar'),
            (cd.get('bio') or '').strip(),
            cd.get('newsletter_activ'),
        ])

    def _trebuie_creat_profil(self):
        cd = self.cleaned_data
        return bool((cd.get('nickname') or '').strip() and cd.get('data_nasterii'))

    def clean(self):
        cleaned_data = super().clean()
        nickname = (cleaned_data.get('nickname') or '').strip()
        data_nasterii = cleaned_data.get('data_nasterii')

        if self._are_campuri_extra_profil():
            if not nickname:
                self.add_error(
                    'nickname',
                    'Pentru a salva avatar/bio/newsletter in Profil, completeaza si Nickname.',
                )
            if not data_nasterii:
                self.add_error(
                    'data_nasterii',
                    'Pentru a salva avatar/bio/newsletter in Profil, completeaza si Data nasterii.',
                )

        
        if nickname and data_nasterii:
            if Profil.objects.filter(nickname__iexact=nickname).exists():
                self.add_error(
                    'nickname',
                    'Acest nickname este deja folosit intr-un alt profil.',
                )

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        nickname = (self.cleaned_data.get('nickname') or '').strip() or None
        data_nasterii = self.cleaned_data.get('data_nasterii')

        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        user.telefon = self.cleaned_data['telefon']
        user.tara = self.cleaned_data['tara']
        user.judet = self.cleaned_data['judet']
        user.nickname = nickname
        user.data_nasterii = data_nasterii

        if commit:
            user.save()
            if self._trebuie_creat_profil():
                Profil.objects.create(
                    utilizator=user,
                    nickname=nickname,
                    data_nasterii=data_nasterii,
                    avatar=self.cleaned_data.get('avatar'),
                    bio=(self.cleaned_data.get('bio') or '').strip() or None,
                    newsletter_activ=bool(self.cleaned_data.get('newsletter_activ')),
                )
        return user

class CustomAuthenticationForm(AuthenticationForm):
    ramane_logat = forms.BooleanField(
        required=False,
        initial=False,
        label='Pastreaza-ma logat timp de o zi',
    )

class EditareDateProfilForm(forms.ModelForm):
    first_name = forms.CharField(max_length=150, required=True, label='Prenume')
    last_name = forms.CharField(max_length=150, required=True, label='Nume de familie')
    email = forms.EmailField(required=True, label='Adresa de email')

    avatar = forms.ImageField(required=False, label='Avatar (optional)')
    bio = forms.CharField(
        required=False,
        label='Bio / Descriere (optional)',
        widget=forms.Textarea(attrs={'rows': 3}),
    )
    newsletter_activ = forms.BooleanField(
        required=False,
        label='Abonare newsletter (optional)',
    )

    class Meta:
        model = Utilizator
        fields = (
            'first_name',
            'last_name',
            'email',
            'telefon',
            'tara',
            'judet',
            'nickname',
            'data_nasterii',
        )
        labels = {
            'telefon': 'Telefon',
            'tara': 'Tara',
            'judet': 'Judet',
            'nickname': 'Nickname (optional)',
            'data_nasterii': 'Data nasterii (optional)',
        }
        help_texts = {
            'nickname': 'Aceeasi valoare este sincronizata in Utilizator si Profil.',
            'data_nasterii': 'Aceeasi valoare este sincronizata in Utilizator si Profil.',
        }
        widgets = {
            'data_nasterii': forms.DateInput(format='%d-%m-%Y', attrs={'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.profil_existent = Profil.objects.filter(utilizator=self.instance).first()
        if self.profil_existent:
            if not self.instance.nickname:
                self.fields['nickname'].initial = self.profil_existent.nickname
            if not self.instance.data_nasterii:
                self.fields['data_nasterii'].initial = self.profil_existent.data_nasterii
            self.fields['avatar'].initial = self.profil_existent.avatar
            self.fields['bio'].initial = self.profil_existent.bio
            self.fields['newsletter_activ'].initial = self.profil_existent.newsletter_activ

    def clean_telefon(self):
        return _valideaza_telefon(self.cleaned_data.get('telefon', ''))

    def clean_tara(self):
        return _valideaza_tara_sau_judet(self.cleaned_data.get('tara', ''), 'Tara')

    def clean_judet(self):
        return _valideaza_tara_sau_judet(self.cleaned_data.get('judet', ''), 'Judetul')

    def clean_nickname(self):
        return _valideaza_nickname_utilizator(self.cleaned_data.get('nickname'))

    def clean_data_nasterii(self):
        return _valideaza_data_nasterii(self.cleaned_data.get('data_nasterii'))

    def clean_email(self):
        email = self.cleaned_data.get('email', '').strip()
        if Utilizator.objects.filter(email__iexact=email).exclude(pk=self.instance.pk).exists():
            raise ValidationError('Aceasta adresa de email este folosita deja de alt cont.')
        return email

    def _are_campuri_extra_profil(self):
        cd = self.cleaned_data
        return any([
            cd.get('avatar'),
            (cd.get('bio') or '').strip(),
            cd.get('newsletter_activ'),
        ])

    def clean(self):
        cleaned_data = super().clean()
        nickname = (cleaned_data.get('nickname') or '').strip()
        data_nasterii = cleaned_data.get('data_nasterii')


        if self.profil_existent or self._are_campuri_extra_profil():
            if not nickname:
                self.add_error('nickname', 'Nickname-ul este obligatoriu pentru profil.')
            if not data_nasterii:
                self.add_error('data_nasterii', 'Data nasterii este obligatorie pentru profil.')

        if nickname and (self.profil_existent or data_nasterii):
            qs = Profil.objects.filter(nickname__iexact=nickname)
            if self.profil_existent:
                qs = qs.exclude(pk=self.profil_existent.pk)
            if qs.exists():
                self.add_error('nickname', 'Acest nickname este deja folosit intr-un alt profil.')

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        nickname = (self.cleaned_data.get('nickname') or '').strip() or None
        data_nasterii = self.cleaned_data.get('data_nasterii')

        user.nickname = nickname
        user.data_nasterii = data_nasterii

        if commit:
            user.save()
            if self.profil_existent:
                profil = self.profil_existent
                profil.nickname = nickname
                profil.data_nasterii = data_nasterii
                profil.bio = (self.cleaned_data.get('bio') or '').strip() or None
                profil.newsletter_activ = bool(self.cleaned_data.get('newsletter_activ'))

                avatar_nou = self.cleaned_data.get('avatar')
                if avatar_nou is False:
                    profil.avatar = None
                elif avatar_nou:
                    profil.avatar = avatar_nou
                profil.save()
            elif nickname and data_nasterii:
                Profil.objects.create(
                    utilizator=user,
                    nickname=nickname,
                    data_nasterii=data_nasterii,
                    avatar=self.cleaned_data.get('avatar') or None,
                    bio=(self.cleaned_data.get('bio') or '').strip() or None,
                    newsletter_activ=bool(self.cleaned_data.get('newsletter_activ')),
                )
        return user
