from io import BytesIO
import base64
import qrcode
from reportlab.pdfgen import canvas

def pick_attr(obj, names, default=''):
    for name in names:
        if hasattr(obj, name):
            value = getattr(obj, name)
            if value is not None:
                return value
    return default

def invoice_data(invoice):
    car_obj = pick_attr(invoice, ['car'], None)
    car_text = '-'
    if car_obj:
        brand = getattr(car_obj, 'brand', '')
        model = getattr(car_obj, 'model', '')
        vin = getattr(car_obj, 'vin', '')
        car_text = f"{brand} {model}".strip()
        if vin:
            car_text = f"{car_text} - {vin}"

    branch_obj = getattr(invoice, 'branch', None)
    branch_name = getattr(branch_obj, 'name', '-') if branch_obj else '-'

    payment_type = pick_attr(invoice, ['payment_type'], '-')
    status = pick_attr(invoice, ['status'], '-')

    get_payment_display = getattr(invoice, 'get_payment_type_display', None)
    if callable(get_payment_display):
        try:
            payment_type = get_payment_display()
        except Exception:
            pass

    get_status_display = getattr(invoice, 'get_status_display', None)
    if callable(get_status_display):
        try:
            status = get_status_display()
        except Exception:
            pass

    return {
        'number': pick_attr(invoice, ['invoice_number', 'number', 'id'], invoice.pk),
        'buyer': str(pick_attr(invoice, ['buyer_name', 'customer_name', 'client_name', 'buyer'], '-')),
        'phone': str(pick_attr(invoice, ['phone', 'mobile'], '-')),
        'car': car_text,
        'branch': branch_name,
        'total': pick_attr(invoice, ['total_price', 'final_total', 'amount', 'grand_total', 'invoice_total', 'total'], 0),
        'tax': pick_attr(invoice, ['tax', 'vat', 'tax_amount', 'vat_amount'], 0),
        'created': str(pick_attr(invoice, ['invoice_date', 'created_at', 'issued_at', 'date'], '-')),
        'payment_type': str(payment_type),
        'status': str(status),
    }

def generate_invoice_pdf(invoice, qr_base64):
    data = invoice_data(invoice)
    buffer = BytesIO()
    c = canvas.Canvas(buffer)

    c.setFont("Helvetica", 12)
    c.drawString(200, 800, "Saudi Tax Invoice")
    c.drawString(50, 760, f"Invoice No: {data['number']}")
    c.drawString(50, 740, f"Customer: {data['buyer']}")
    c.drawString(50, 720, f"Phone: {data['phone']}")
    c.drawString(50, 700, f"Car: {data['car']}")
    c.drawString(50, 680, f"Branch: {data['branch']}")
    c.drawString(50, 660, f"Date: {data['created']}")
    c.drawString(50, 640, f"Total: {data['total']}")
    c.drawString(50, 620, f"VAT: {data['tax']}")

    qr_raw = base64.b64decode(qr_base64)
    qr = qrcode.make(qr_raw)
    qr_path = "/tmp/qr_invoice.png"
    qr.save(qr_path)
    c.drawImage(qr_path, 390, 620, width=140, height=140)

    c.showPage()
    c.save()
    buffer.seek(0)
    return buffer
