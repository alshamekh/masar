from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _

class SiteconfigConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'siteconfig'
    verbose_name = _('إعدادات المنصة')

    def ready(self):
        from django.apps import apps
        from siteconfig.models import SiteSetting

        try:
            s = SiteSetting.objects.first()
            if not s:
                return

            mapping = {
                'cars': s.cars_label,
                'sales': s.invoices_label,
                'delivery': s.delivery_label,
                'branches': s.branches_label,
                'user_roles': s.roles_label,
            }

            for app in apps.get_app_configs():
                if app.label in mapping:
                    app.verbose_name = mapping[app.label]

        except Exception:
            pass
