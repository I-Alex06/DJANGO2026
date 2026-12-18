from django import template
register = template.Library()
from videostore.models import JocVideo

@register.simple_tag
def stergema():
    return ", ".join(list(JocVideo.objects.values_list('titlu', flat=True)))
