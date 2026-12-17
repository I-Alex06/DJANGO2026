from django.http import HttpResponse
import datetime as dt
import re
from django.core.mail import send_mail
from django.shortcuts import render
from django.template.loader import render_to_string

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

def produse(request):
    creeaza_accesare(request)
    return render(request, "in_lucru.html", {"nume_pagina": "Produse"})


def contact(request):
    creeaza_accesare(request)
    return render(request, "in_lucru.html", {"nume_pagina": "Contact"})


def cos_virtual(request):
    creeaza_accesare(request)
    return render(request, "in_lucru.html", {"nume_pagina": "Cos Virtual"})


def evenimente(request):
    creeaza_accesare(request)
    return render(request, "in_lucru.html", {"nume_pagina": "Evenimente"})


def locatii(request):
    creeaza_accesare(request)
    return render(request, "in_lucru.html", {"nume_pagina": "Locatii Magazin"})

# def pdf(request):
#     pass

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

