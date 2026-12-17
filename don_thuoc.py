"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""
import re


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def normalize_phone(phone_text):
    phone = ''.join(phone_text.split())
    if not re.fullmatch(r'0[0-9]{9}', phone):
        raise ValueError('Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0')
    return phone


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = []
    seen = set()
    for part in text.split(','):
        part = part.strip()
        match = re.fullmatch(r'([A-Za-z0-9]{2,8})\s+[xX]\s*(0*[1-9]|0*10)', part)
        if not match:
            raise ValueError(f'Dòng thuốc sai dạng: {part}')
        code = match.group(1).upper()
        if code in seen:
            raise ValueError(f'Thuốc lặp trong đơn: {code}')
        seen.add(code)
        items.append((code, int(match.group(2).lstrip('0'))))
    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = normalize_phone(phone_text)
    items = parse_items(items_text)
    # Chỉ cấp mã sau khi toàn bộ dữ liệu hợp lệ.
    code = f'DT{book["next"]:04d}'
    book['orders'][code] = {'phone': phone, 'items': items}
    book['by_phone'].setdefault(phone, []).append(code)
    book['next'] += 1
    return code


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = normalize_phone(phone_text)
    codes = book['by_phone'].get(phone)
    if not codes:
        raise ValueError(f'Khách {phone} chưa có đơn')
    return codes.copy()


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    totals = {}
    for order_code in orders_of(book, phone_text):
        for code, quantity in book['orders'][order_code]['items']:
            totals[code] = totals.get(code, 0) + quantity
    # Dict giữ thứ tự xuất hiện; max giữ phần tử đầu khi bằng nhau.
    code = max(totals, key=totals.get)
    return code, totals[code]


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    code = order_text.strip().upper()
    if code not in book['orders']:
        raise ValueError(f'Không có đơn {code}')
    phone = book['orders'].pop(code)['phone']
    book['by_phone'][phone].remove(code)
    if not book['by_phone'][phone]:
        del book['by_phone'][phone]
    return phone
