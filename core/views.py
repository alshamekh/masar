from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.db.models import Q
from django.contrib.auth import get_user_model, logout

from cars.models import Car
from branches.models import Branch
from .forms import (
    CustomUserCreateForm, CustomUserUpdateForm,
    CarCreateForm, BranchCreateForm,
    InvoiceCreateForm, DeliveryCreateForm
)
from .pdf import generate_invoice_pdf, invoice_data
from .zatca import generate_zatca_qr
import base64
from pathlib import Path as _P

def _logo_data_uri(p,m):
 p=_P(p)
 return '' if not p.exists() else f'data:{m};base64,'+base64.b64encode(p.read_bytes()).decode()


def _file_data_uri(path_str, mime):
    import base64
    from pathlib import Path
    p = Path(path_str)
    if not p.exists():
        return ''
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


User = get_user_model()

try:
    from sales.models import Invoice
except Exception:
    Invoice = None

try:
    from delivery.models import Delivery
except Exception:
    Delivery = None

@login_required
def dashboard(request):
    context = {
        "cars_count": Car.objects.count(),
        "branches_count": Branch.objects.count(),
        "invoices_count": Invoice.objects.count() if Invoice else 0,
        "delivery_count": Delivery.objects.count() if Delivery else 0,
        "latest_cars": Car.objects.order_by('-id')[:10],
        "latest_invoices": Invoice.objects.order_by('-id')[:5] if Invoice else [],
        "user": request.user,
    }
    return render(request, 'core/dashboard.html', context)

@login_required
def users_page(request):
    return render(request, 'core/users.html', {'users': User.objects.order_by('-id')})

@login_required
def add_user_page(request):
    if request.method == 'POST':
        form = CustomUserCreateForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم إنشاء المستخدم بنجاح')
            return redirect('/users/')
    else:
        form = CustomUserCreateForm()
    return render(request, 'core/add_user.html', {'form': form})

@login_required
def edit_user_page(request, pk):
    obj = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = CustomUserUpdateForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تحديث المستخدم بنجاح')
            return redirect('/users/')
    else:
        form = CustomUserUpdateForm(instance=obj)
    return render(request, 'core/add_user.html', {'form': form, 'edit_mode': True})

@login_required
def delete_user_page(request, pk):
    obj = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'تم حذف المستخدم')
        return redirect('/users/')
    return render(request, 'core/delete_confirm.html', {'title': 'حذف المستخدم', 'name': obj.username})

@login_required
def cars_page(request):
    from django.db.models import Q
    from cars.models import Car

    q = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()

    cars = Car.objects.all().order_by('-id')

    if q:
        cars = cars.filter(
            Q(brand__icontains=q) |
            Q(model__icontains=q) |
            Q(vin__icontains=q) |
            Q(plate_number__icontains=q)
        )

    if status:
        cars = cars.filter(status=status)

    return render(request, 'core/cars.html', {
        'cars': cars,
        'q': q,
        'current_status': status,
        'status_choices': Car.STATUS_CHOICES,
    })


@login_required
def add_car_page(request):
    if request.method == 'POST':
        form = CarCreateForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'تمت إضافة السيارة بنجاح')
            return redirect('/cars/')
    else:
        form = CarCreateForm()
    return render(request, 'core/add_car.html', {'form': form})

@login_required
def edit_car_page(request, pk):
    obj = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        form = CarCreateForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تحديث السيارة بنجاح')
            return redirect('/cars/')
    else:
        form = CarCreateForm(instance=obj)
    return render(request, 'core/add_car.html', {'form': form, 'edit_mode': True, 'car_id': obj.id})

@login_required
def delete_car_page(request, pk):
    obj = get_object_or_404(Car, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'تم حذف السيارة')
        return redirect('/cars/')
    return render(request, 'core/delete_confirm.html', {'title': 'حذف السيارة', 'name': f'{obj.brand} {obj.model}'})

@login_required
def branches_page(request):
    return render(request, 'core/branches.html', {'branches': Branch.objects.order_by('-id')})

@login_required
def add_branch_page(request):
    if request.method == 'POST':
        form = BranchCreateForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'تمت إضافة الفرع بنجاح')
            return redirect('/branches/')
    else:
        form = BranchCreateForm()
    return render(request, 'core/add_branch.html', {'form': form})

@login_required
def edit_branch_page(request, pk):
    obj = get_object_or_404(Branch, pk=pk)
    if request.method == 'POST':
        form = BranchCreateForm(request.POST, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تحديث الفرع بنجاح')
            return redirect('/branches/')
    else:
        form = BranchCreateForm(instance=obj)
    return render(request, 'core/add_branch.html', {'form': form, 'edit_mode': True})

@login_required
def delete_branch_page(request, pk):
    obj = get_object_or_404(Branch, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'تم حذف الفرع')
        return redirect('/branches/')
    return render(request, 'core/delete_confirm.html', {'title': 'حذف الفرع', 'name': obj.name})

@login_required
def invoices_page(request):
    items = Invoice.objects.order_by('-id') if Invoice else []
    return render(request, 'core/invoices.html', {'invoices': items})

@login_required
def add_invoice_page(request):
    if not Invoice or not InvoiceCreateForm:
        messages.error(request, 'قسم الفواتير غير جاهز')
        return redirect('/dashboard/')
    if request.method == 'POST':
        form = InvoiceCreateForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'تمت إضافة الفاتورة بنجاح')
            return redirect('/invoices/')
    else:
        form = InvoiceCreateForm()
    return render(request, 'core/add_invoice.html', {'form': form})

@login_required
def edit_invoice_page(request, pk):
    if not Invoice or not InvoiceCreateForm:
        messages.error(request, 'قسم الفواتير غير جاهز')
        return redirect('/dashboard/')
    obj = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        form = InvoiceCreateForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تحديث الفاتورة بنجاح')
            return redirect('/invoices/')
    else:
        form = InvoiceCreateForm(instance=obj)
    return render(request, 'core/add_invoice.html', {'form': form, 'edit_mode': True})

@login_required
def delete_invoice_page(request, pk):
    if not Invoice:
        messages.error(request, 'قسم الفواتير غير جاهز')
        return redirect('/dashboard/')
    obj = get_object_or_404(Invoice, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'تم حذف الفاتورة')
        return redirect('/invoices/')
    return render(request, 'core/delete_confirm.html', {'title': 'حذف الفاتورة', 'name': getattr(obj, 'invoice_number', obj.pk)})

@login_required
def invoice_detail_page(request, pk):
    import base64
    from io import BytesIO
    import qrcode

    if not Invoice:
        messages.error(request, 'قسم الفواتير غير جاهز')
        return redirect('/dashboard/')

    invoice = get_object_or_404(Invoice, pk=pk)
    data = invoice_data(invoice)

    qr_tlv = generate_zatca_qr(
        seller="شركة وكيلات الجزيرة للسيارات",
        vat="300000000000003",
        timestamp=str(data.get('created', '')),
        total=str(data.get('total', 0)),
        vat_total=str(data.get('tax', 0))
    )

    qr = qrcode.make(qr_tlv)
    buf = BytesIO()
    qr.save(buf, format='PNG')
    qr_img = base64.b64encode(buf.getvalue()).decode()

    arabic_labels = {
        'invoice_number': 'رقم الفاتورة',
        'invoice_date': 'تاريخ الفاتورة',
        'created_at': 'تاريخ الإنشاء',
        'updated_at': 'آخر تحديث',
        'buyer_name': 'اسم المشتري',
        'customer_name': 'اسم العميل',
        'client_name': 'اسم العميل',
        'phone': 'رقم الجوال',
        'mobile': 'رقم الجوال',
        'car': 'السيارة',
        'vehicle': 'السيارة',
        'branch': 'الفرع',
        'status': 'الحالة',
        'payment_type': 'طريقة الدفع',
        'sale_type': 'نوع البيع',
        'total_price': 'الإجمالي',
        'final_total': 'الإجمالي النهائي',
        'grand_total': 'الإجمالي النهائي',
        'amount': 'المبلغ',
        'total': 'الإجمالي',
        'tax': 'الضريبة',
        'vat': 'ضريبة القيمة المضافة',
        'tax_amount': 'قيمة الضريبة',
        'vat_amount': 'قيمة الضريبة',
        'notes': 'ملاحظات',
        'description': 'الوصف',
        'code': 'الرمز',
        'number': 'الرقم',
    }

    rows = []
    for field in invoice._meta.fields:
        name = field.name
        if name == 'id':
            continue
        label = arabic_labels.get(name, getattr(field, 'verbose_name', name))
        try:
            value = getattr(invoice, name)
        except Exception:
            value = ''

        if hasattr(field, 'choices') and field.choices:
            display_method = getattr(invoice, f'get_{name}_display', None)
            if callable(display_method):
                try:
                    value = display_method()
                except Exception:
                    pass

        if value is None or value == '':
            value = '-'

        rows.append({
            'name': name,
            'label': str(label),
            'value': str(value),
        })

    return render(request, 'core/invoice_detail.html', {
        'invoice': invoice,
        'invoice_data': data,
        'qr_img': qr_img,
        'rows': rows,
        'ford_logo': _file_data_uri('/home/ubuntu/car_platform/static/logos/ford.png', 'image/png'),
        'company_round': _file_data_uri('/home/ubuntu/car_platform/static/logos/company-round.jpeg', 'image/jpeg'),
        'company_banner': _file_data_uri('/home/ubuntu/car_platform/static/logos/company.png', 'image/png'),
    })

@login_required
def invoice_pdf_view(request, pk):
    from django.template.loader import render_to_string
    from weasyprint import HTML
    import base64
    from io import BytesIO
    import qrcode

    if not Invoice:
        messages.error(request, 'قسم الفواتير غير جاهز')
        return redirect('/dashboard/')

    invoice = get_object_or_404(Invoice, pk=pk)
    data = invoice_data(invoice)

    qr_tlv = generate_zatca_qr(
        seller="شركة وكيلات الجزيرة للسيارات",
        vat="300000000000003",
        timestamp=str(data.get('created', '')),
        total=str(data.get('total', 0)),
        vat_total=str(data.get('tax', 0))
    )

    qr = qrcode.make(qr_tlv)
    buf = BytesIO()
    qr.save(buf, format='PNG')
    qr_img = base64.b64encode(buf.getvalue()).decode()

    html = render_to_string('core/invoice_pdf.html', {
        'invoice': invoice,
        'invoice_data': data,
        'qr_img': qr_img,
    })

    pdf = HTML(string=html).write_pdf()
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'inline; filename="invoice-{data["number"]}.pdf"'
    return response

@login_required
def delivery_page(request):
    items = Delivery.objects.order_by('-id') if Delivery else []
    return render(request, 'core/delivery.html', {'deliveries': items})

@login_required
def add_delivery_page(request):
    if not DeliveryCreateForm:
        messages.error(request, 'قسم التسليم غير جاهز')
        return redirect('/dashboard/')
    if request.method == 'POST':
        form = DeliveryCreateForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'تمت إضافة عملية التسليم بنجاح')
            return redirect('/delivery/')
    else:
        form = DeliveryCreateForm()
    return render(request, 'core/add_delivery.html', {'form': form})

@login_required
def edit_delivery_page(request, pk):
    if not Delivery or not DeliveryCreateForm:
        messages.error(request, 'قسم التسليم غير جاهز')
        return redirect('/dashboard/')
    obj = get_object_or_404(Delivery, pk=pk)
    if request.method == 'POST':
        form = DeliveryCreateForm(request.POST, request.FILES, instance=obj)
        if form.is_valid():
            form.save()
            messages.success(request, 'تم تحديث عملية التسليم بنجاح')
            return redirect('/delivery/')
    else:
        form = DeliveryCreateForm(instance=obj)
    return render(request, 'core/add_delivery.html', {'form': form, 'edit_mode': True})

@login_required
def delete_delivery_page(request, pk):
    if not Delivery:
        messages.error(request, 'قسم التسليم غير جاهز')
        return redirect('/dashboard/')
    obj = get_object_or_404(Delivery, pk=pk)
    if request.method == 'POST':
        obj.delete()
        messages.success(request, 'تم حذف عملية التسليم')
        return redirect('/delivery/')
    return render(request, 'core/delete_confirm.html', {'title': 'حذف التسليم', 'name': str(obj)})

@login_required
def profile_page(request):
    return render(request, 'core/profile.html')

@login_required
def notifications_page(request):
    data = [
        {"title": "تم تسجيل الدخول بنجاح"},
        {"title": "آخر تحديث تم تطبيقه على اللوحة"},
        {"title": "النظام يعمل بشكل طبيعي"},
    ]
    return render(request, 'core/notifications.html', {'items': data})

@login_required
def apps_page(request):
    return render(request, 'core/apps.html')

@login_required
def language_page(request):
    return render(request, 'core/language.html')

@login_required
def smart_search(request):
    q = request.GET.get('q', '').strip()
    results = []

    if not q:
        return JsonResponse({"results": []})

    car_qs = Car.objects.filter(
        Q(brand__icontains=q) |
        Q(model__icontains=q) |
        Q(vin__icontains=q) |
        Q(plate_number__icontains=q)
    ).order_by('-id')[:8]

    for car in car_qs:
        results.append({
            "title": f"سيارة: {car.brand} {car.model}",
            "subtitle": f"VIN: {car.vin}",
            "url": "/cars/"
        })

    branch_qs = Branch.objects.filter(
        Q(name__icontains=q) |
        Q(code__icontains=q)
    ).order_by('-id')[:5]

    for b in branch_qs:
        results.append({
            "title": f"فرع: {b.name}",
            "subtitle": f"الرمز: {getattr(b, 'code', '')}",
            "url": "/branches/"
        })

    user_qs = User.objects.filter(
        Q(username__icontains=q) |
        Q(email__icontains=q)
    ).order_by('-id')[:5]

    for u in user_qs:
        results.append({
            "title": f"مستخدم: {u.username}",
            "subtitle": u.email or "بدون بريد",
            "url": "/users/"
        })

    if Invoice:
        inv_qs = Invoice.objects.order_by('-id')[:5]
        for inv in inv_qs:
            num = getattr(inv, 'invoice_number', inv.pk)
            buyer = getattr(inv, 'buyer_name', '')
            if q.lower() in str(num).lower() or q.lower() in str(buyer).lower():
                results.append({
                    "title": f"فاتورة: {num}",
                    "subtitle": f"المشتري: {buyer}",
                    "url": f"/invoices/{inv.pk}/"
                })

    return JsonResponse({"results": results[:15]})

@login_required
def logout_view(request):
    logout(request)
    return redirect('/login/')
