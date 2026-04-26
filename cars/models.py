from django.db import models


class Car(models.Model):
    logo = models.ImageField(upload_to='logos/', null=True, blank=True, verbose_name='شعار الماركة')

    ZONE_CHOICES = [
        ('for_sale', 'مخزون البيع'),
        ('display', 'العرض'),
        ('test_drive', 'التجربة'),
        ('fleet', 'استخدام المعرض'),
    ]

    STATUS_CHOICES = [
        ('received', 'تم الاستلام'),
        ('available', 'متاحة للبيع'),
        ('reserved', 'محجوزة'),
        ('preparing', 'جاري التجهيز'),
        ('registration_issued', 'تم إصدار الرخصة'),
        ('invoiced', 'تمت الفوترة'),
        ('ready_delivery', 'جاهزة للتسليم'),
        ('delivered', 'تم التسليم'),
        ('maintenance', 'في الصيانة'),
        ('cancelled', 'ملغاة'),
    ]

    SALE_TYPE_CHOICES = [
        ('cash', 'كاش'),
        ('bank', 'بنك'),
        ('company', 'شركة'),
        ('', 'غير محدد'),
    ]

    vin = models.CharField(max_length=100, unique=True, verbose_name='رقم الهيكل / VIN')
    plate_number = models.CharField(max_length=50, blank=True, null=True, verbose_name='رقم اللوحة')
    brand = models.CharField(max_length=100, verbose_name='الماركة')
    model = models.CharField(max_length=100, verbose_name='الموديل')
    year = models.PositiveIntegerField(verbose_name='سنة الصنع')
    color = models.CharField(max_length=50, blank=True, null=True, verbose_name='اللون')

    branch = models.ForeignKey('branches.Branch', on_delete=models.CASCADE, related_name='cars', verbose_name='الفرع')
    zone = models.CharField(max_length=20, choices=ZONE_CHOICES, default='for_sale', verbose_name='المنطقة')
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='received', verbose_name='الحالة')

    sale_type = models.CharField(max_length=20, choices=SALE_TYPE_CHOICES, blank=True, default='', verbose_name='نوع البيع')
    price = models.DecimalField(max_digits=12, decimal_places=2, default=0, verbose_name='السعر')
    mileage = models.PositiveIntegerField(default=0, verbose_name='المسافة المقطوعة')
    notes = models.TextField(blank=True, null=True, verbose_name='ملاحظات')
    image = models.ImageField(upload_to='cars/', blank=True, null=True, verbose_name='الصورة الرئيسية')

    arrived_at = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ دخول السيارة')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-arrived_at']
        verbose_name = 'سيارة'
        verbose_name_plural = 'السيارات'

    def __str__(self):
        return f"{self.brand} {self.model} - {self.vin}"

    def _plate_parts(self):
        raw = self.plate_number or ''
        parts = raw.split('|')
        while len(parts) < 4:
            parts.append('')
        return {
            'ar_letters': parts[0],
            'en_letters': parts[1],
            'ar_numbers': parts[2],
            'en_numbers': parts[3],
        }

    @property
    def plate_ar_letters(self):
        return self._plate_parts()['ar_letters']

    @property
    def plate_en_letters(self):
        return self._plate_parts()['en_letters']

    @property
    def plate_ar_numbers(self):
        return self._plate_parts()['ar_numbers']

    @property
    def plate_en_numbers(self):
        return self._plate_parts()['en_numbers']


class CarMovement(models.Model):
    ACTION_CHOICES = [
        ('checkin', 'استلام'),
        ('assign_zone', 'توجيه منطقة'),
        ('reserve', 'حجز'),
        ('prepare', 'تجهيز'),
        ('issue_registration', 'إصدار رخصة'),
        ('invoice', 'فوترة'),
        ('ready_delivery', 'جاهزة للتسليم'),
        ('deliver', 'تسليم'),
        ('cancel', 'إلغاء'),
        ('maintenance_out', 'خروج صيانة'),
        ('maintenance_return', 'عودة من صيانة'),
        ('test_drive_out', 'خروج تجربة'),
        ('test_drive_return', 'عودة تجربة'),
    ]

    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='movements')
    action = models.CharField(max_length=30, choices=ACTION_CHOICES)
    note = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'حركة سيارة'
        verbose_name_plural = 'حركات السيارات'

    def __str__(self):
        return f"{self.car.vin} - {self.get_action_display()}"
