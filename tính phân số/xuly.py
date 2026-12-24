
from math import gcd


def rut_gon(ps):
    tu, mau = ps
    if mau < 0:
        tu, mau = -tu, -mau
    u = gcd(tu, mau)
    return [tu // u, mau // u]


def chuyen_list(chuoi_tu, chuoi_mau):
    """Chuỗi nhập từ giao diện -> list [tử, mẫu]"""
    try:
        ps = [int(chuoi_tu), int(chuoi_mau)]
    except ValueError:
        raise ValueError("Vui lòng nhập số nguyên vào tất cả các ô")
    if ps[1] == 0:
        raise ValueError("Mẫu số phải khác 0")
    return ps


def chuyen_chuoi(ps):
    """list [tử, mẫu] -> chuỗi để in ra giao diện"""
    if ps[1] == 1:
        return str(ps[0])
    return f"{ps[0]}/{ps[1]}"


def cong(a, b):
    return rut_gon([a[0] * b[1] + b[0] * a[1], a[1] * b[1]])


def tru(a, b):
    return rut_gon([a[0] * b[1] - b[0] * a[1], a[1] * b[1]])


def nhan(a, b):
    return rut_gon([a[0] * b[0], a[1] * b[1]])


def chia(a, b):
    if b[0] == 0:
        raise ValueError("Không thể chia cho phân số bằng 0")
    return rut_gon([a[0] * b[1], a[1] * b[0]])
