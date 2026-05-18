print("==================================================================")
print("     CHÀO MỪNG ĐẾN VỚI KIOSK TỰ PHỤC VỤ - BỆNH VIỆN SỨC KHỎE VÀNG ")
print("  Vui lòng đọc kỹ hướng dẫn và nhập thông tin chính xác dưới đây  ")
print("==================================================================") 

patient_name = str(input("Mời bạn nhập họ và tên: "))
patient_code = str(input("Mời bạn nhập số CCCD: "))
body_temperature = float(input("Mời bạn nhập nhiệt độ cơ thể: "))
heart_rate = int(input("Mời bạn nhập nhịp tim: "))
patient_weight = float(input("Mời bạn nhập cân nặng: "))


print("--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print("Họ và tên bệnh nhân: ", patient_name)
print("Số CCCD của bệnh nhân: ", patient_code)
print("=======================================================")
print("Nhiệt độ cơ thể bệnh nhân: ", body_temperature)
print("Nhịp tim bệnh nhân: ", heart_rate)
print("Cân nặng bệnh nhân: ", patient_weight)
print("=======================================================")
print("Hãy cầm phiếu này đến phòng khám chuyên khoa của viện")


# hệ thống it log để kiểm tra kiểu dữ liệu 

print("patient_name: ", type(patient_name))
print("patient_code: ", type(patient_code))
print("body_temperature: ", type(body_temperature))
print("heart_rate: ", type(heart_rate))
print("patient_weight: ", type(patient_weight)) 