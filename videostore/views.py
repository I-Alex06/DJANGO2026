from django.http import HttpResponse
import datetime as dt
import re
import json
from pathlib import Path
from django.conf import settings
from django.core.mail import send_mail
from django.shortcuts import render
from django.template.loader import render_to_string
from django.contrib import messages
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm

from .forms import ContactForm, InscriereEvenimentForm, JocVideoForm,CustomAuthenticationForm,EditareDateProfilForm,InregistrareForm
from .models import Categorie, EvenimentPromotional, JocVideo, Profil, SediuMagazin
LUNI = (
    "Ianuarie",
    "Februarie",
    "Martie",
    "Aprilie",
    "Mai",
    "Iunie",
    "Iulie",
    "August",
    "Septembrie",
    "Octombrie",
    "Noiembrie",
    "Decembrie"
)
ZILE = (
    "Luni",
    "Marti",
    "Miercuri",
    "Joi",
    "Vineri",
    "Sambata",
    "Duminica"
)


def formateaza_data_romana(moment, format):
    valori = {
        "a": ZILE[moment.weekday()][:3],
        "A": ZILE[moment.weekday()],
        "b": LUNI[moment.month - 1][:3],
        "B": LUNI[moment.month - 1],
        "d": f"{moment.day:02d}",
        "H": f"{moment.hour:02d}",
        "M": f"{moment.minute:02d}",
        "m": f"{moment.month:02d}",
        "S": f"{moment.second:02d}",
        "Y": f"{moment.year:04d}",
        "y": f"{moment.year % 100:02d}",
    }
    return re.sub(
        r"%([aAbBdHMSmyY])",
        lambda potrivire: valori[potrivire.group(1)],
        format,
    )

def trimite_email():
    send_mail(
        subject='Salutare!',
        message='Salut. Ce mai faci?',
        html_message='<h1>Salut</h1><p>Ce mai faci?</p>',
        from_email='alex.videostore@gmail.com',
        recipient_list=['alex.videostore@gmail.com'],
        fail_silently=False,
    )
def _salveaza_date_utilizator_in_sesiune(request, user):
    """Memoreaza datele din Utilizator si (daca exista) Profil in request.session."""
    request.session['date_utilizator'] = {
        'id': user.id,
        'username': user.username,
        'first_name': user.first_name or '-',
        'last_name': user.last_name or '-',
        'email': user.email or '-',
        'telefon': user.telefon or '-',
        'tara': user.tara or '-',
        'judet': user.judet or '-',
        'nickname': user.nickname or '-',
        'data_nasterii': user.data_nasterii.strftime('%d.%m.%Y') if user.data_nasterii else '-',
    }

    profil = Profil.objects.filter(utilizator=user).first()
    if profil:
        request.session['date_profil'] = {
            'id_profil': profil.id_profil,
            'nickname': profil.nickname,
            'avatar_url': profil.avatar.url if profil.avatar else None,
            'bio': profil.bio or '-',
            'data_nasterii': profil.data_nasterii.strftime('%d.%m.%Y') if profil.data_nasterii else '-',
            'newsletter_activ': 'Da' if profil.newsletter_activ else 'Nu',
        }
    else:
        request.session['date_profil'] = None

class Accesare:

    _urmatorul_id = 1
    FORMAT_DATA_IMPLICIT = "%A, %d %B %Y, %H:%M"

    def __init__(self, ip_client, url, parametri=None):
        self.id = Accesare._urmatorul_id
        Accesare._urmatorul_id += 1
        self.ip_client = ip_client
        self.url = url
        self.parametri = {} if parametri is None else dict(parametri)
        self.data = dt.datetime.now()

    def lista_parametri(self):
        return [(nume, valoare) for nume, valoare in self.parametri.items()]
    def string_url(self):
        return self.url + ("?" + "&".join(f"{nume}={valoare}" for nume, valoare in self.parametri.items()) if self.parametri else "")
    def pagina(self):
        return "/"+self.url.split("?")[0].split("/")[-2]
    def calculeaza_data(self, format=FORMAT_DATA_IMPLICIT,tip=""):
        if tip=="zi":
            return formateaza_data_romana(self.data, "%d %B %Y")
        elif tip=="timp":
            return formateaza_data_romana(self.data, "%H:%M:%S")
        return formateaza_data_romana(self.data, format)
    def __str__(self):
        return f"Id: {self.id}, IP: {self.ip_client}, string_url: {self.string_url()}, pagina: {self.pagina()}, calculeaza_data: {self.calculeaza_data()}, lista_parametri: {self.lista_parametri()}"


accesari = []
def creeaza_accesare(request):
    acc=Accesare(
        ip_client=request.IP,
        url=request.get_full_path(),
        parametri=request.GET.dict(),
    )
    accesari.append(acc)
    print(acc)
    return acc


def emails(request):
    trimite_email()
    return HttpResponse("Email trimis cu succes!")

def index(request):
    creeaza_accesare(request)
    return render(
        request,
        "index.html",
        {
            "descriere_proiect": "Un magazin web care vinde jocuri video in format digital si fizic."
        },
    )


def despre(request):
    creeaza_accesare(request)
    return render(request, "despre.html")




def info(request):
    accesare = creeaza_accesare(request)
    tip = request.GET.get("data", "")
    return render(
        request,
        "info.html",
        {
            "data_formatata": accesare.calculeaza_data(tip=tip),
        },
    )
    
    
def log(request):
    accesare_originala = creeaza_accesare(request)
    erori = []
    status_code = 200

    valoare_ultimele = request.GET.get("ultimele")
    accesari_ultimele = []
    if valoare_ultimele is None:
        accesari_ultimele = list(accesari)
    else:
        try:
            ultimele = int(valoare_ultimele)
            if ultimele < 0:
                erori.append("Eroare: ultimele nu este pozitiv")
                status_code = 400
            else:
                nr_accesari = len(accesari)
                if ultimele > nr_accesari:
                    accesari_ultimele = list(accesari)
                    erori.append(f"Exista doar {nr_accesari} accesari fata de {ultimele} accesari cerute")
                else:
                    accesari_ultimele = accesari[-ultimele:] if ultimele else []
        except ValueError:
            erori.append("Eroare: ultimele nu este o valoare numerica intreaga")
            status_code = 400

    accesari_iduri = []
    iduri = request.GET.getlist("iduri")
    if iduri:
        try:
            iduri_cerute = [int(id_accesare) for valoare in iduri for id_accesare in valoare.split(",") if id_accesare.strip()]
            dubluri = request.GET.get("dubluri", "false").lower() == "true"
            if not dubluri:
                iduri_cerute = list(dict.fromkeys(iduri_cerute))

            accesari_dupa_id = {acc.id: acc for acc in accesari}
            accesari_iduri = [accesari_dupa_id[id_acc] for id_acc in iduri_cerute if id_acc in accesari_dupa_id]
        except ValueError:
            erori.append("Eroare: iduri nu sunt numere intregi")
            status_code = 400


    param_accesari = request.GET.get("accesari")
    detalii_accesari = []
    if param_accesari == "detalii":
        detalii_accesari = [{"id": acc.id, "data": acc.calculeaza_data()} for acc in accesari]

    lista_parametri = accesare_originala.lista_parametri()

    context = {
        "accesari_ultimele": accesari_ultimele,
        "accesari_iduri": accesari_iduri,
        "param_accesari": param_accesari,
        "detalii_accesari": detalii_accesari,
        "nr_total_accesari": len(accesari),
        "lista_parametri": lista_parametri,
        "erori": erori,
    }
    return render(request, "log.html", context, status=status_code)


def _salveaza_in_json(nume_fisier, inregistrare):
    folder_date = Path(settings.BASE_DIR) / 'date_formulare'
    folder_date.mkdir(exist_ok=True)
    cale = folder_date / nume_fisier

    try:
        with open(cale, 'r', encoding='utf-8') as f:
            lista = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        lista = []

    lista.append(inregistrare)
    with open(cale, 'w', encoding='utf-8') as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)


def produse(request):
    jocuri = JocVideo.objects.select_related('categorie', 'dezvoltator').all()
    categorie_id = request.GET.get('categorie')
    pret_max = request.GET.get('pret_max')

    filtre_active = []

    if categorie_id:
        jocuri = jocuri.filter(categorie_id=categorie_id)
        filtre_active.append(f'categorie={categorie_id}')

    if pret_max:
        try:
            valoare_pret = float(pret_max)
            if valoare_pret <= 0:
                raise ValueError('Pret negativ sau zero')
            jocuri = jocuri.filter(pret__lte=valoare_pret)
            filtre_active.append(f'pret maxim={valoare_pret:.2f} RON')
        except ValueError:
            # ERROR #1: valoare invalida in filtrul de pret
            messages.error(
                request,
                f'Valoarea "{pret_max}" nu este un pret valid. Introduceti un numar pozitiv.',
            )

    nr_rezultate = jocuri.count()

    messages.debug(
        request,
        f'[produse] GET={dict(request.GET)} | Rezultate: {nr_rezultate}',
    )

    if filtre_active:
        if nr_rezultate == 0:

            messages.warning(
                request,
                'Nu exista jocuri care sa corespunda filtrelor selectate. Incercati alte filtre.',
            )
        else:
            messages.info(
                request,
                f'Afisam {nr_rezultate} jocuri pentru filtrele active: {", ".join(filtre_active)}.',
            )

    return render(
        request,
        'produse.html',
        {
            'jocuri': jocuri,
            'categorii': Categorie.objects.all(),
        },
    )


def detalii_joc(request, id_joc):
    joc = get_object_or_404(
        JocVideo.objects.select_related('categorie', 'dezvoltator').prefetch_related('dlc_uri', 'platforme'),
        pk=id_joc,
    )

    messages.debug(
        request,
        f'[detalii_joc] id_joc={joc.id_joc} | DLC-uri: {joc.dlc_uri.count()} | Platforme: {joc.platforme.count()}',
    )

    if joc.stoc == 0:
        messages.warning(
            request,
            f'Jocul "{joc.titlu}" nu mai este momentan in stoc.',
        )
    elif joc.stoc <= 3:
        messages.warning(
            request,
            f'Stoc limitat pentru "{joc.titlu}"! Mai sunt disponibile doar {joc.stoc} bucati.',
        )

    return render(request, 'detalii_joc.html', {'joc': joc})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            _salveaza_in_json(
                'mesaje_contact.json',
                {
                    'nume': form.cleaned_data['nume'],
                    'email': form.cleaned_data['email'],
                    'mesaj': form.cleaned_data['mesaj'],
                    'data_trimitere': timezone.now().isoformat(),
                },
            )
            messages.success(
                request,
                f'Multumim, {form.cleaned_data["nume"]}! Mesajul tau a fost trimis si iti vom raspunde pe email.',
            )
            return redirect('contact')
        else:
            messages.error(
                request,
                'Mesajul nu a putut fi trimis. Verifica campurile marcate mai jos si incearca din nou.',
            )
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})


def evenimente(request):
    acum = timezone.now()
    evenimente = EvenimentPromotional.objects.select_related('sediu').all()

    if request.method == 'POST':
        form = InscriereEvenimentForm(request.POST)
        if form.is_valid():
            eveniment = form.cleaned_data['eveniment']
            if eveniment.data_ora_inceput < acum:
                messages.warning(
                    request,
                    f'Evenimentul "{eveniment.titlu}" a avut deja loc. Alege un eveniment viitor.',
                )
            else:
                _salveaza_in_json(
                    'inscrieri_evenimente.json',
                    {
                        'nume': form.cleaned_data['nume'],
                        'email': form.cleaned_data['email'],
                        'id_eveniment': eveniment.id_eveniment,
                        'titlu_eveniment': eveniment.titlu,
                        'data_inscriere': acum.isoformat(),
                    },
                )
                messages.success(
                    request,
                    f'Inscrierea ta la "{eveniment.titlu}" a fost confirmata! Vei primi detaliile pe {form.cleaned_data["email"]}.',
                )
                return redirect('evenimente')
        else:
            messages.error(
                request,
                'Inscrierea la eveniment a esuat. Completeaza corect numele, emailul si selecteaza un eveniment.',
            )
    else:
        form = InscriereEvenimentForm()
        nr_viitoare = evenimente.filter(data_ora_inceput__gte=acum).count()
        nr_online = evenimente.filter(sediu__isnull=True).count()
        messages.info(
            request,
            f'Calendarul contine {nr_viitoare} evenimente promotionale viitoare ({nr_online} online).',
        )

    return render(
        request,
        'evenimente.html',
        {
            'evenimente': evenimente,
            'form': form,
        },
    )




def cos_virtual(request):
    creeaza_accesare(request)
    return render(request, "in_lucru.html", {"nume_pagina": "Cos Virtual"})


# def evenimente(request):
#     creeaza_accesare(request)
#     return render(request, "in_lucru.html", {"nume_pagina": "Evenimente"})


def locatii(request):
    creeaza_accesare(request)
    sedii = SediuMagazin.objects.all()
    return render(request, 'locatii.html', {'sedii': sedii})

def detalii_sediu(request, id_sediu):
    creeaza_accesare(request)
    sediu = get_object_or_404(
        SediuMagazin.objects.prefetch_related('evenimente'),
        pk=id_sediu,
    )
    return render(request, 'detalii_sediu.html', {'sediu': sediu})


def detalii_eveniment(request, id_eveniment):
    creeaza_accesare(request)
    eveniment = get_object_or_404(
        EvenimentPromotional.objects.select_related('sediu').prefetch_related('jocuri'),
        pk=id_eveniment,
    )
    return render(request, 'detalii_eveniment.html', {'eveniment': eveniment})
from weasyprint import HTML

def pdf(request):
    response = HttpResponse(content_type='application/pdf')
    try:
        cod_html=render_to_string("template.html",
                {
                    "nr_factura": 12345,
                    "nume_client": "Alex",
                })
        html = HTML(string=cod_html)
        print(cod_html)
        html.write_pdf("temp.pdf")
        pdf=html.write_pdf()
        # print(pdf)
        response.write(pdf)
    except Exception as e:
        print(f"Eroare: {e}")
    return response

def adauga_joc(request):
    if request.method == 'POST':
        form = JocVideoForm(request.POST)
        if form.is_valid():
            joc = form.save(commit=False)

            pret_euro = form.cleaned_data['pret_baza_euro']
            curs = form.cleaned_data['curs_euro_ron']
            joc.pret = round(pret_euro * curs, 2)

            joc.save()
            form.save_m2m()

            messages.success(
                request,
                f'Jocul "{joc.titlu}" a fost adaugat cu succes la pretul calculat de {joc.pret:.2f} RON.',
            )
            return redirect('detalii_joc', id_joc=joc.id_joc)
        else:
            messages.error(
                request,
                'Formularul contine erori de validare. Verificati mesajele afisate mai jos.',
            )
    else:
        form = JocVideoForm()

    return render(request, 'adauga_joc.html', {'form': form})


def inregistrare_view(request):
    if request.user.is_authenticated:
        return redirect('profil')

    if request.method == 'POST':
        form = InregistrareForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Contul a fost creat cu succes! Te poti autentifica acum.',
            )
            return redirect('login')
        else:
            messages.error(
                request,
                'Inregistrarea a esuat. Verifica erorile afisate in formular.',
            )
    else:
        form = InregistrareForm()

    return render(request, 'inregistrare.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('profil')

    if request.method == 'POST':
        form = CustomAuthenticationForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)


            if form.cleaned_data.get('ramane_logat'):
                request.session.set_expiry(24 * 60 * 60)
            else:
                request.session.set_expiry(0)

            _salveaza_date_utilizator_in_sesiune(request, user)

            messages.success(request, f'Bine ai revenit, {user.username}!')
            return redirect('profil')
        else:
            messages.error(request, 'Username sau parola incorecte.')
    else:
        form = CustomAuthenticationForm()

    return render(request, 'login.html', {'form': form})


@login_required(login_url='login')
def logout_view(request):
    logout(request)
    messages.info(request, 'Te-ai deconectat cu succes.')
    return redirect('index')


@login_required(login_url='login')
def profil_view(request):
    if 'date_utilizator' not in request.session:
        _salveaza_date_utilizator_in_sesiune(request, request.user)

    context = {
        'date_utilizator': request.session.get('date_utilizator'),
        'date_profil': request.session.get('date_profil'),
    }
    return render(request, 'profil.html', context)


@login_required(login_url='login')
def editeaza_profil_view(request):
    if request.method == 'POST':
        form = EditareDateProfilForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            user = form.save()
            # Actualizeaza datele memorate in sesiune imediat dupa salvare
            _salveaza_date_utilizator_in_sesiune(request, user)
            messages.success(request, 'Datele contului si ale profilului au fost actualizate.')
            return redirect('profil')
        else:
            messages.error(request, 'Nu s-au putut salva modificarile. Verifica erorile din formular.')
    else:
        form = EditareDateProfilForm(instance=request.user)

    return render(request, 'editeaza_profil.html', {'form': form})


@login_required(login_url='login')
def schimba_parola_view(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            user = form.save()
            # Pastreaza utilizatorul autentificat dupa schimbarea parolei
            update_session_auth_hash(request, user)
            messages.success(request, 'Parola a fost schimbata cu succes.')
            return redirect('profil')
        else:
            messages.error(request, 'Parola nu a putut fi schimbata. Verifica campurile de mai jos.')
    else:
        form = PasswordChangeForm(user=request.user)

    return render(request, 'schimba_parola.html', {'form': form})

def randare_eroare_403(request, titlu="", mesaj_personalizat=""):
    nr_accesari_403 = request.session.get("nr_accesari_403", 0) + 1
    request.session["nr_accesari_403"] = nr_accesari_403

    context = {
        "titlu": titlu,
        "mesaj_personalizat": mesaj_personalizat,
        "nr_accesari_403": nr_accesari_403,
        "n_max_403": settings.N_MAX_403,
    }
    return render(request, "403.html", context, status=403)


def interzis_view(request):
    return randare_eroare_403(
        request,
        titlu="", 
        mesaj_personalizat="Aceasta este o ruta de test la care accesul este interzis tuturor utilizatorilor.",
    )