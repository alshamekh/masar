from django.db import models

class Branch(models.Model):
    STATUS_CHOICES = [
        ('active', 'نشط'),
        ('setup', 'تحت الإعداد'),
        ('closed', 'مغلق مؤقتاً'),
    ]

    name = models.CharField(max_length=150, unique=True)
    code = models.CharField(max_length=30, unique=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.code})"
