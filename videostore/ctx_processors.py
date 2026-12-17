import datetime as dt
from django.conf import settings
def date_firma(request):
    return {
        'firma': settings.DATE_FIRMA,
        'an_curent': dt.datetime.now().year,
    } 