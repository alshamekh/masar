from django.db import models
from django.utils import timezone
from cars.models import Car

class Invoice(models.Model):
    PAYMENT_CHOICES = [
        ('cash', 'كاش'),
        ('installment', 'تقسيط'),
        ('company', 'شركة'),
    ]

    STATUS_CHOICES = [
        ('pending', 'معلقة'),
        ('issued', 'صادرة'),
        ('cancelled', 'ملغاة'),
    ]

    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='invoices', verbose_name='السيارة')
    invoice_number = models.CharField(max_length=100, unique=True, blank=True, verbose_name='رقم الفاتورة')
    buyer_name = models.CharField(max_length=255, verbose_name='اسم المشتري')
    phone = models.CharField(max_length=50, blank=True, null=True, verbose_name='رقم الجوال')
    total_price = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='الإجمالي')
    payment_type = models.CharField(max_length=20, choices=PAYMENT_CHOICES, default='cash', verbose_name='طريقة الدفع')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='issued', verbose_name='الحالة')
    invoice_date = models.DateField(default=timezone.localdate, verbose_name='تاريخ الفاتورة')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='تاريخ الإنشاء')
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-id']
        verbose_name = 'فاتورة'
        verbose_name_plural = 'الفواتير'

    def __str__(self):
        return self.invoice_number or f"INV-{self.pk}"

    @property
    def branch(self):
        try:
            return self.car.branch
        except Exception:
            return None

    @property
    def tax(self):
        # يمكن تعديلها لاحقًا حسب إعدادات الضريبة
        return 0

    def save(self, *args, **kwargs):
        if not self.invoice_date:
            self.invoice_date = timezone.localdate()

        if not self.invoice_number:
            branch_obj = self.branch
            branch_code = 'N'
            if branch_obj is not None:
                raw = getattr(branch_obj, 'code', None) or getattr(branch_obj, 'name', None) or 'N'
                branch_code = ''.join(ch for ch in str(raw).upper() if ch.isalnum()) or 'N'

            year = str(self.invoice_date.year)[-2:]
            prefix = f"{branch_code}{year}-"

            last = self.__class__.objects.filter(invoice_number__startswith=prefix).order_by('-id').first()
            seq = 1
            if last and last.invoice_number:
                try:
                    seq = int(str(last.invoice_number).split('-')[-1]) + 1
                except Exception:
                    seq = self.__class__.objects.filter(invoice_number__startswith=prefix).count() + 1

            self.invoice_number = f"{prefix}{seq}"

        super().save(*args, **kwargs)
