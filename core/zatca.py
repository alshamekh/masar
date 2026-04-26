import base64

def _tlv(tag, value):
    value = str(value).encode('utf-8')
    return bytes([tag]) + bytes([len(value)]) + value

def generate_zatca_qr(seller, vat, timestamp, total, vat_total):
    tlv_data = b''.join([
        _tlv(1, seller),
        _tlv(2, vat),
        _tlv(3, timestamp),
        _tlv(4, total),
        _tlv(5, vat_total),
    ])
    return base64.b64encode(tlv_data).decode()
