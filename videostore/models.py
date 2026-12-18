from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser
from django.urls import reverse



class Categorie(models.Model):
    id_categorie = models.AutoField(primary_key=True)
    nume = models.CharField(
        max_length=80,
        unique=True,
        error_messages={
            'unique': 'Exista deja o categorie cu acest nume.',
            'max_length': 'Numele categoriei nu poate depasi 80 de caractere.',
            'blank': 'Numele categoriei este obligatoriu.',
        },
    )
    descriere = models.TextField()
    culoare = models.CharField(
        max_length=7,
        default="#257FCE",
        blank=True,
        help_text='Cod hexazecimal folosit la stilizarea categoriei in interfata (ex: #257FCE).',
    )
    sigla = models.ImageField(
        upload_to='sigle_categorii/',
        blank=True,
        help_text='Imaginea/iconita asociata categoriei (format PNG, JPG sau SVG).',
    )
    prioritate_afisare = models.IntegerField(
        default=10,
        help_text='Numar intreg >= 1; valorile mai mici apar primele in meniul principal.',
    )

    class Meta:
        ordering = ['prioritate_afisare', 'nume']
        verbose_name = 'Categorie'
        verbose_name_plural = 'Categorii'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(prioritate_afisare__gte=1)
                & (models.Q(culoare='') | models.Q(culoare__startswith='#')),
                name='categorie_prioritate_si_culoare_hex',
            ),
        ]

    def __str__(self):
        return self.nume


class Dezvoltator(models.Model):
    id_dezvoltator = models.AutoField(primary_key=True)
    nume = models.CharField(
        max_length=100,
        unique=True,
        error_messages={
            'unique': 'Acest studio dezvoltator exista deja in baza de date.',
            'max_length': 'Numele dezvoltatorului nu poate depasi 100 de caractere.',
        },
    )
    tara_origine = models.CharField(max_length=60)
    an_infiintare = models.IntegerField(
        null=True,
        blank=True,
        help_text='Anul fondarii studioului (1950-2026); se lasa gol daca nu este cunoscut public.',
    )
    site_web = models.URLField(
        max_length=200,
        null=True,
        blank=True,
        help_text='Adresa oficiala a studioului; se lasa gol pentru studiouri mici sau inchise.',
        error_messages={
            'invalid': 'Introduceti o adresa URL valida (ex: https://example.com).',
        },
    )

    class Meta:
        ordering = ['nume']
        verbose_name = 'Dezvoltator'
        verbose_name_plural = 'Dezvoltatori'
        indexes = [
            models.Index(fields=['tara_origine'], name='idx_dezvoltator_tara'),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(an_infiintare__isnull=True)
                | (models.Q(an_infiintare__gte=1950) & models.Q(an_infiintare__lte=2026)),
                name='dezvoltator_an_infiintare_valid',
            ),
        ]

    def __str__(self):
        return self.nume


class CompaniePartenera(models.Model):
    class TipParteneriat(models.TextChoices):
        DISTRIBUTIE_FIZICA = 'FIZIC', 'Distributie Fizica'
        DISTRIBUTIE_DIGITALA = 'DIGITAL', 'Distributie Digitala'
        LICENTIERE = 'LICENTIERE', 'Licentiere'

    id_partener = models.AutoField(primary_key=True)
    nume = models.CharField(max_length=120)
    tara_sediu = models.CharField(max_length=60)
    tip_parteneriat = models.CharField(
        max_length=20,
        choices=TipParteneriat.choices,
        default=TipParteneriat.DISTRIBUTIE_DIGITALA,
    )
    email_contact = models.EmailField(
        unique=True,
        error_messages={
            'unique': 'Aceasta adresa de email este deja asociata unui alt partener.',
            'invalid': 'Introduceti o adresa de email valida.',
        },
    )

    class Meta:
        verbose_name = 'Companie Partenera'
        verbose_name_plural = 'Companii Partenere'

    def __str__(self):
        return f'{self.nume} ({self.get_tip_parteneriat_display()})'


class Platforma(models.Model):
    class TipSuport(models.TextChoices):
        DIGITAL = 'DIGITAL', 'Digital'
        FIZIC = 'FIZIC', 'Fizic'
        HIBRID = 'HIBRID', 'Hibrid'

    id_platforma = models.AutoField(primary_key=True)
    nume = models.CharField(
        max_length=60,
        unique=True,
        error_messages={
            'unique': 'Aceasta platforma exista deja in catalog.',
            'max_length': 'Numele platformei poate avea cel mult 60 de caractere.',
        },
    )
    producator = models.CharField(max_length=80)
    tip_suport = models.CharField(
        max_length=15,
        choices=TipSuport.choices,
        default=TipSuport.HIBRID,
    )
    este_activa = models.BooleanField(default=True)

    class Meta:
        verbose_name = 'Platforma'
        verbose_name_plural = 'Platforme'

    def __str__(self):
        return self.nume


class JocVideo(models.Model):
    class RatingPegi(models.TextChoices):
        PEGI_3 = 'PEGI 3', 'PEGI 3'
        PEGI_7 = 'PEGI 7', 'PEGI 7'
        PEGI_12 = 'PEGI 12', 'PEGI 12'
        PEGI_16 = 'PEGI 16', 'PEGI 16'
        PEGI_18 = 'PEGI 18', 'PEGI 18'

    id_joc = models.AutoField(primary_key=True)
    titlu = models.CharField(
        max_length=150,
        error_messages={
            'max_length': 'Titlul jocului nu poate depasi 150 de caractere.',
            'blank': 'Titlul jocului este obligatoriu.',
        },
    )
    descriere = models.TextField()
    limbi_disponibile = models.JSONField(
        default=list,
        blank=True,
        help_text='Lista JSON cu codurile limbilor suportate (ex: ["RO", "EN", "FR"]).',
    )
    pret = models.FloatField()
    stoc = models.IntegerField(default=0)
    data_lansare = models.DateField(
        null=True,
        blank=True,
        help_text='Se lasa gol pentru jocurile anuntate fara data fixa de lansare (TBA).',
    )
    rating_pegi = models.CharField(
        max_length=10,
        choices=RatingPegi.choices,
        default=RatingPegi.PEGI_12,
        error_messages={
            'invalid_choice': 'Selectati un rating PEGI valid din lista disponibila.',
        },
    )
    este_editie_limitata = models.BooleanField(
        default=False,
        help_text='Daca este bifat, pretul jocului trebuie sa fie de cel putin 100 RON.',
    )

    #One to Many
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.PROTECT,
        related_name='jocuri',
    )
    dezvoltator = models.ForeignKey(
        Dezvoltator,
        on_delete=models.PROTECT,
        related_name='jocuri',
    )

    #Many to Many
    platforme = models.ManyToManyField(
        Platforma,
        related_name='jocuri',
        blank=True,
    )
    parteneri = models.ManyToManyField(
        CompaniePartenera,
        related_name='jocuri',
        blank=True,
    )

    class Meta:
        ordering = ['-data_lansare', 'titlu']
        verbose_name = 'Joc Video'
        verbose_name_plural = 'Jocuri Video'
        indexes = [
            models.Index(fields=['titlu'], name='idx_joc_titlu'),
            models.Index(fields=['pret'], name='idx_joc_pret'),
            models.Index(fields=['data_lansare'], name='idx_joc_data_lansare'),
            models.Index(fields=['rating_pegi'], name='idx_joc_rating_pegi'),
        ]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(pret__gt=0) & models.Q(stoc__gte=0),
                name='joc_pret_pozitiv_stoc_nenegativ',
            ),
            models.CheckConstraint(
                condition=models.Q(este_editie_limitata=False) | models.Q(pret__gte=100),
                name='joc_editie_limitata_pret_minim',
            ),
        ]

    def __str__(self):
        return self.titlu
    def get_absolute_url(self):
            return reverse('detalii_joc', kwargs={'id_joc': self.id_joc})


class DLC(models.Model):
    joc = models.ForeignKey(
        JocVideo,
        on_delete=models.CASCADE,
        related_name='dlc_uri',
    )
    nr_expansiune = models.IntegerField(
        help_text='Numarul de ordine al expansiunii in cadrul jocului de baza (unic per joc: 1, 2, 3...).',
    )
    titlu = models.CharField(max_length=150)
    pret_suplimentar = models.FloatField(default=0.0)
    data_lansare = models.DateField(
        null=True,
        blank=True,
        help_text='Se lasa gol daca expansiunea este anuntata fara data exacta (TBA).',
    )
    dimensiune_gb = models.FloatField(
        null=True,
        blank=True,
        help_text='Spatiul necesar in GB; se lasa gol daca expansiunea este nelansata (TBA) sau nu necesita descarcare separata.',
    )

    class Meta:
        ordering = ['joc', 'nr_expansiune']
        verbose_name = 'DLC'
        verbose_name_plural = 'DLC-uri'
        constraints = [
            models.UniqueConstraint(
                fields=['joc', 'nr_expansiune'],
                name='unique_dlc_per_joc',
            ),
            models.CheckConstraint(
                condition=models.Q(nr_expansiune__gte=1)
                & models.Q(pret_suplimentar__gte=0)
                & (models.Q(dimensiune_gb__isnull=True) | models.Q(dimensiune_gb__gt=0)),
                name='dlc_valori_valide',
            ),
        ]

    def __str__(self):
        return f'{self.joc.titlu} - DLC #{self.nr_expansiune}: {self.titlu}'


class SediuMagazin(models.Model):
    id_sediu = models.AutoField(primary_key=True)
    nume_sediu = models.CharField(max_length=100)
    adresa_completa = models.CharField(max_length=255)
    telefon_contact = models.CharField(max_length=20)
    are_zona_testare = models.BooleanField(
        default=False,
        help_text='Bifati daca sediul are console sau PC-uri disponibile pentru testarea jocurilor.',
    )

    class Meta:
        verbose_name = 'Sediu Magazin'
        verbose_name_plural = 'Sedii Magazin'

    def __str__(self):
        return self.nume_sediu
    def get_absolute_url(self):
        return reverse('detalii_sediu', kwargs={'id_sediu': self.id_sediu})


class EvenimentPromotional(models.Model):
    class TipEveniment(models.TextChoices):
        LANSARE = 'LANSARE', 'Lansare'
        TURNEU = 'TURNEU', 'Turneu'
        REDUCERI = 'REDUCERI', 'Reduceri'
        PREZENTARE = 'PREZENTARE', 'Prezentare'

    id_eveniment = models.AutoField(primary_key=True)
    titlu = models.CharField(max_length=150)
    descriere = models.TextField()
    data_ora_inceput = models.DateTimeField(
        default=timezone.now,
        help_text='Implicit ia data si ora adaugarii; se poate modifica pentru evenimente programate ulterior.',
    )
    tip_eveniment = models.CharField(
        max_length=20,
        choices=TipEveniment.choices,
        default=TipEveniment.PREZENTARE,
    )

    sediu = models.ForeignKey(
        SediuMagazin,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='evenimente',
        help_text='Obligatoriu pentru evenimentele fizice (Lansare, Turneu); gol pentru cele online.',
    )

    jocuri = models.ManyToManyField(
        JocVideo,
        related_name='evenimente',
        blank=True,
    )

    class Meta:
        ordering = ['-data_ora_inceput']
        verbose_name = 'Eveniment Promotional'
        verbose_name_plural = 'Evenimente Promotionale'
        indexes = [
            models.Index(fields=['data_ora_inceput'], name='idx_eveniment_data'),
        ]
        constraints = [
            models.CheckConstraint(
                condition=~models.Q(tip_eveniment__in=['LANSARE', 'TURNEU'])
                | models.Q(sediu__isnull=False),
                name='eveniment_fizic_necesita_sediu',
            ),
        ]

    def __str__(self):
        return f'{self.titlu} ({self.get_tip_eveniment_display()})'
    def get_absolute_url(self):
            return reverse('detalii_eveniment', kwargs={'id_eveniment': self.id_eveniment})

class Utilizator(AbstractUser):
    # Mosteneste din AbstractUser: id, username, first_name, last_name, email, password
    telefon = models.CharField(
        max_length=20,
        error_messages={
            'blank': 'Numarul de telefon este obligatoriu.',
            'max_length': 'Numarul de telefon nu poate depasi 20 de caractere.',
        },
    )
    tara = models.CharField(max_length=60, default='Romania')
    judet = models.CharField(max_length=60)
    nickname = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        help_text='Camp optional - Nickname.',
    )
    data_nasterii = models.DateField(

        null=True,
        blank=True,
        help_text='Camp optional - Data nasterii.',
    )


    REQUIRED_FIELDS = ['email', 'telefon', 'tara', 'judet']

    class Meta:
        ordering = ['username']
        verbose_name = 'Utilizator'
        verbose_name_plural = 'Utilizatori'

    def __str__(self):
        nume_complet = self.get_full_name()
        return f'{self.username} ({nume_complet})' if nume_complet else self.username


class Profil(models.Model):
    id_profil = models.AutoField(primary_key=True)
    utilizator = models.OneToOneField(
        Utilizator,
        on_delete=models.CASCADE,
        related_name='profil',
    )
    nickname = models.CharField(
        max_length=20,
        unique=True,
        error_messages={
            'unique': 'Acest nickname de gaming este deja folosit.',
        },
    )
    avatar = models.ImageField(
        upload_to='avatare_utilizatori/',
        null=True,
        blank=True,
        help_text='Imagine de profil (optional).',
    )
    bio = models.TextField(
        null=True,
        blank=True,
        help_text='Scurta descriere afisata pe profil (optional).',
    )
    data_nasterii = models.DateField(
        
    )
    newsletter_activ = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Profil'
        verbose_name_plural = 'Profile'

    def __str__(self):
        return f'Profil {self.nickname} ({self.utilizator.username})'


class Departament(models.Model):
    id_departament = models.AutoField(primary_key=True)
    nume = models.CharField(
        max_length=100,
        unique=True,
        error_messages={
            'unique': 'Exista deja un departament cu acest nume.',
        },
    )
    descriere = models.TextField()
    buget_anual = models.FloatField()

    # Relatie 0..1 : 0..1 cu Angajat (poate fi null daca postul de sef este vacant)
    sef = models.OneToOneField(
        'Angajat',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='departament_condus',
        help_text='Angajatul care conduce departamentul (poate ramane gol).',
    )

    class Meta:
        ordering = ['nume']
        verbose_name = 'Departament'
        verbose_name_plural = 'Departamente'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(buget_anual__gte=0),
                name='departament_buget_nenegativ',
            ),
        ]

    def __str__(self):
        return self.nume


class Angajat(models.Model):
    id_angajat = models.AutoField(primary_key=True)
    
    utilizator = models.OneToOneField(
        Utilizator,
        on_delete=models.CASCADE,
        related_name='angajat',
    )
    departament = models.ForeignKey(
        Departament,
        on_delete=models.PROTECT,
        related_name='angajati',
    )
    functie = models.CharField(max_length=100)
    data_angajare = models.DateField()
    salariu = models.FloatField()
    este_activ = models.BooleanField(default=True)

    class Meta:
        ordering = ['departament', 'functie']
        verbose_name = 'Angajat'
        verbose_name_plural = 'Angajati'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(salariu__gt=0),
                name='angajat_salariu_pozitiv',
            ),
        ]

    def __str__(self):
        return f'{self.utilizator.username} - {self.functie} ({self.departament.nume})'


class Voucher(models.Model):
    id_voucher = models.AutoField(primary_key=True)
    cod = models.CharField(
        max_length=30,
        unique=True,
        error_messages={
            'unique': 'Acest cod de voucher exista deja.',
        },
    )
    procent_reducere = models.IntegerField(
        help_text='Procent intreg de reducere cuprins intre 1 si 100.',
    )
    data_expirare = models.DateField()
    este_activ = models.BooleanField(default=True)

    class Meta:
        ordering = ['-data_expirare']
        verbose_name = 'Voucher'
        verbose_name_plural = 'Vouchere'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(procent_reducere__gte=1)
                & models.Q(procent_reducere__lte=100),
                name='voucher_procent_valid',
            ),
        ]

    def __str__(self):
        return f'{self.cod} (-{self.procent_reducere}%)'


class Comanda(models.Model):
    class StatusComanda(models.TextChoices):
        IN_ASTEPTARE = 'IN_ASTEPTARE', 'In asteptare'
        CONFIRMATA = 'CONFIRMATA', 'Confirmata'
        EXPEDIATA = 'EXPEDIATA', 'Expediata'
        LIVRATA = 'LIVRATA', 'Livrata'
        ANULATA = 'ANULATA', 'Anulata'

    class MetodaPlata(models.TextChoices):
        CARD = 'CARD', 'Card'
        RAMBURS = 'RAMBURS', 'Ramburs'
        TRANSFER = 'TRANSFER', 'Transfer'

    id_comanda = models.AutoField(primary_key=True)
    utilizator = models.ForeignKey(
        Utilizator,
        on_delete=models.PROTECT,
        related_name='comenzi',
    )
    voucher = models.ForeignKey(
        Voucher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='comenzi',
    )
    produse = models.ManyToManyField(
        JocVideo,
        through='ElementComanda',
        related_name='comenzi',
    )
    data_inregistrare = models.DateTimeField(auto_now_add=True)
    livrare_curier = models.BooleanField(default=True)
    status = models.CharField(
        max_length=20,
        choices=StatusComanda.choices,
        default=StatusComanda.IN_ASTEPTARE,
    )
    metoda_plata = models.CharField(
        max_length=20,
        choices=MetodaPlata.choices,
        default=MetodaPlata.CARD,
    )

    class Meta:
        ordering = ['-data_inregistrare']
        verbose_name = 'Comanda'
        verbose_name_plural = 'Comenzi'
        indexes = [
            models.Index(fields=['status'], name='idx_comanda_status'),
            models.Index(fields=['data_inregistrare'], name='idx_comanda_data'),
        ]

    def __str__(self):
        return f'Comanda #{self.id_comanda} - {self.utilizator.username} ({self.get_status_display()})'


class ElementComanda(models.Model):
    comanda = models.ForeignKey(
        Comanda,
        on_delete=models.CASCADE,
        related_name='elemente',
    )
    joc = models.ForeignKey(
        JocVideo,
        on_delete=models.PROTECT,
        related_name='elemente_comanda',
    )
    cantitate = models.IntegerField(default=1)

    class Meta:
        verbose_name = 'Element Comanda'
        verbose_name_plural = 'Elemente Comanda'
        constraints = [
            models.UniqueConstraint(
                fields=['comanda', 'joc'],
                name='unique_joc_per_comanda',
            ),
            models.CheckConstraint(
                condition=models.Q(cantitate__gte=1),
                name='element_comanda_cantitate_pozitiva',
            ),
        ]

    def __str__(self):
        return f'Comanda #{self.comanda.id_comanda}: {self.joc.titlu} x{self.cantitate}'


class Review(models.Model):
    id_review = models.AutoField(primary_key=True)
    utilizator = models.ForeignKey(
        Utilizator,
        on_delete=models.CASCADE,
        related_name='review_uri',
    )
    joc = models.ForeignKey(
        JocVideo,
        on_delete=models.CASCADE,
        related_name='review_uri',
    )
    nota = models.IntegerField(
        help_text='Nota acordata jocului (intre 1 si 5).',
    )
    titlu = models.CharField(max_length=120)
    comentariu = models.TextField()
    data_postare = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-data_postare']
        verbose_name = 'Review'
        verbose_name_plural = 'Review-uri'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(nota__gte=1) & models.Q(nota__lte=5),
                name='review_nota_intre_1_si_5',
            ),
            models.UniqueConstraint(
                fields=['utilizator', 'joc'],
                name='unique_review_utilizator_joc',
            ),
        ]

    def __str__(self):
        return f'{self.joc.titlu} - {self.nota}/5 ({self.utilizator.username})'


class ListaFavorite(models.Model):
    id_lista = models.AutoField(primary_key=True)
    utilizator = models.ForeignKey(
        Utilizator,
        on_delete=models.CASCADE,
        related_name='liste_favorite',
    )
    jocuri = models.ManyToManyField(
        JocVideo,
        related_name='liste_favorite',
        blank=True,
    )
    nume_lista = models.CharField(max_length=100)
    data_creare = models.DateTimeField(auto_now_add=True)
    este_publica = models.BooleanField(default=False)

    class Meta:
        ordering = ['-data_creare']
        verbose_name = 'Lista Favorite'
        verbose_name_plural = 'Liste Favorite'

    def __str__(self):
        return f'{self.nume_lista} ({self.utilizator.username})'