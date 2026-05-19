'''
luồng chạy
Bắt đầu chương trình

Nhập tên bệnh nhân
Nhập tuổi
Nhập SpO2
Nhập nhịp tim
Nhập BHYT

Kiểm tra phân luồng:
    Nếu SpO2 < 90 hoặc nhịp tim > 120
        Báo động đỏ
    Elif SpO2 từ 90-95 hoặc nhịp tim từ 100-120
        Báo động vàng
    Else
        Xanh

Tính viện phí:
    Nếu tuổi < 6 hoặc tuổi >= 80
        Miễn phí
    Elif có BHYT
        Giảm 50%
    Else
        Thu 100%

In phiếu khám bệnh điện tử

In log hệ thống bằng type()

Kết thúc chương trình
'''

name = input("Nhap ho va ten benh nhan: ")

age = int(input("Nhap tuoi benh nhan: "))

spo2 = int(input("Nhap chi so SpO2 (%): "))

heart = int(input("Nhap nhip tim (nhip/phut): "))

insurance = input("Ban co the BHYT khong? (yes/no): ")

# ===== PHAN LUONG Y KHOA =====

if spo2 < 90 or heart > 120:
    result = "BAO DONG DO - CAP CUU KHAN"

elif (spo2 >= 90 and spo2 <= 95) or (
    heart >= 100 and heart <= 120
):
    result = "BAO DONG VANG - THEO DOI SAT"

else:
    result = "XANH - KHAM THUONG"

# ===== TINH VIEN PHI =====

if age < 6 or age >= 80:
    fee = 0

elif insurance == "yes":
    fee = 250000

else:
    fee = 500000

# ===== PHIEU KHAM BENH =====

print("\n========== PHIEU KHAM BENH DIEN TU ==========")

print("Ho ten:", name)
print("Tuoi:", age)
print("SpO2:", spo2, "%")
print("Nhip tim:", heart, "nhip/phut")
print("Phan luong:", result)
print("Tam ung vien phi:", fee, "VND")

# ===== LOG HE THONG =====

print("\n========== LOG HE THONG ==========")

print("name =", type(name))
print("age =", type(age))
print("spo2 =", type(spo2))
print("heart =", type(heart))
print("insurance =", type(insurance))