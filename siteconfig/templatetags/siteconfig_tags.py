from django import template
from siteconfig.models import SiteSetting

register = template.Library()

@register.simple_tag
def site_setting():
    obj = SiteSetting.objects.first()
    if not obj:
        obj = SiteSetting.objects.create()
    return obj
