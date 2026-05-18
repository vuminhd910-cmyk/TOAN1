
import random  

print("     HỆ THỐNG ĐÓN TIẾP & KHỞI TẠO THẺ BỆNH NHÂN TỰ ĐỘNG      ")
print("        (Vui lòng nhập chính xác thông tin yêu cầu)         ")

patient_name = str(input("- Nhập họ và tên bệnh nhân (Ví dụ: Nguyễn Văn A): "))
gender = str(input("- Nhập giới tính (Ví dụ: Nam / Nữ): "))
birth_year = int(input("- Nhập năm sinh (Chỉ nhập số, ví dụ: 1995): ")) 
phone_number = str(input("- Nhập số điện thoại (Ví dụ: 0912345678): "))
email = str(input("- Nhập địa chỉ email (Ví dụ: nva@gmail.com): "))
symptoms = str(input("- Nhập triệu chứng ban đầu (Ví dụ: Ho sốt, đau họng): "))
examination_fee = float(input("- Nhập chi phí khám ban đầu (Chỉ nhập số, ví dụ: 150000): "))  

random_digits = random.randint(100, 999)
patient_code = f"BN{birth_year}{random_digits}"

print("               THẺ THÔNG TIN BỆNH NHÂN            ")
print(" MÃ BỆNH NHÂN   : ",patient_code )
print(" Họ và tên      : ",patient_name)
print(" Giới tính      : ", gender)
print(" Năm sinh       : ",birth_year)
print(" Số điện thoại  : ", phone_number)
print(" Email          : ", email)
print(" Triệu chứng    : ", symptoms)
print(" Chi phí khám   : ", examination_fee)  

# KIỂM TRA KIỂU DỮ LIỆU HỆ THỐNG (LOG DÀNH CHO IT)
print("[HỆ THỐNG LOG KIỂM TRA KIỂU DỮ LIỆU]")
print(type(patient_code))
print(type(patient_name))
print(type(gender))
print(type(birth_year))
print(type(phone_number))
print(type(email))
print(type(symptoms))
print(type(examination_fee)) 