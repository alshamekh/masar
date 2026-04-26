from django.db import models

class SiteSetting(models.Model):
    THEME_CHOICES = [
        ('yellow_black', 'أصفر وأسود'),
        ('blue_dark', 'أزرق وداكن'),
        ('white_clean', 'أبيض نظيف'),
    ]

    MODE_CHOICES = [
        ('dark', 'ليلي'),
        ('light', 'نهاري'),
    ]

    FONT_CHOICES = [
        ('Tajawal', 'تجوال'),
        ('Cairo', 'القاهرة'),
        ('Reem Kufi', 'ريم كوفي'),
    ]

    site_name = models.CharField(max_length=255, default='منصة السيارات')
    site_subtitle = models.CharField(max_length=255, blank=True, default='نظام إدارة معرض السيارات')
    admin_search_placeholder = models.CharField(max_length=255, default='ابحث في اللوحة...')
    cars_label = models.CharField(max_length=255, default='السيارات')
    invoices_label = models.CharField(max_length=255, default='الفواتير')
    delivery_label = models.CharField(max_length=255, default='التسليم')
    branches_label = models.CharField(max_length=255, default='الفروع')
    roles_label = models.CharField(max_length=255, default='الأدوار والصلاحيات')

    font_family = models.CharField(max_length=50, choices=FONT_CHOICES, default='Tajawal')
    theme = models.CharField(max_length=50, choices=THEME_CHOICES, default='yellow_black')
    mode = models.CharField(max_length=20, choices=MODE_CHOICES, default='dark')

    primary_color = models.CharField(max_length=20, default='#facc15')
    sidebar_color = models.CharField(max_length=20, default='#111827')
    text_on_primary = models.CharField(max_length=20, default='#000000')
    text_on_dark = models.CharField(max_length=20, default='#ffffff')

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "إعدادات المنصة"

    class Meta:
        verbose_name = 'إعدادات المنصة'
        verbose_name_plural = 'إعدادات المنصة'
