from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from cars.models import Car
from branches.models import Branch

User = get_user_model()

try:
    from sales.models import Invoice
except Exception:
    Invoice = None

try:
    from delivery.models import Delivery
except Exception:
    Delivery = None

class CustomUserCreateForm(UserCreationForm):
    email = forms.EmailField(required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2', 'is_staff', 'is_active')

class CustomUserUpdateForm(UserChangeForm):
    password = None
    class Meta:
        model = User
        fields = ('username', 'email', 'is_staff', 'is_active')

class CarCreateForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = '__all__'

class BranchCreateForm(forms.ModelForm):
    class Meta:
        model = Branch
        fields = '__all__'

if Invoice:
    class InvoiceCreateForm(forms.ModelForm):
        class Meta:
            model = Invoice
            fields = '__all__'
            widgets = {
                'invoice_date': forms.DateInput(attrs={'type': 'date'}),
            }

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)

            labels = {
                'invoice_number': 'رقم الفاتورة',
                'invoice_date': 'تاريخ الفاتورة',
                'buyer_name': 'اسم المشتري',
                'phone': 'رقم الجوال',
                'car': 'السيارة',
                'total_price': 'الإجمالي',
                'payment_type': 'طريقة الدفع',
                'status': 'الحالة',
            }

            for name, field in self.fields.items():
                if name in labels:
                    field.label = labels[name]
                cls = field.widget.attrs.get('class', '')
                field.widget.attrs['class'] = (cls + ' form-control').strip()

            if 'invoice_number' in self.fields:
                self.fields['invoice_number'].required = False
                self.fields['invoice_number'].widget = forms.HiddenInput()
else:
    InvoiceCreateForm = None

if Delivery:
    class DeliveryCreateForm(forms.ModelForm):
        class Meta:
            model = Delivery
            fields = '__all__'
else:
    DeliveryCreateForm = None
