patient_name = input("Nhập tên bệnh nhân: ")
patient_year_birth = int(input("Nhập năm sinh: "))
patient_day_sick = int(input("Nhập số ngày bị bệnh: "))
patient_temperature = float(input("Nhập nhiệt độ cơ thể (Độ C): "))
patient_price = int(input("Nhập giá bán: "))
patient_age = 2026 - patient_year_birth
patient_surcharge = 0.1 * patient_price
total_price = patient_price + patient_surcharge

if patient_name == "":
    print("Tên không hợp lệ")

elif patient_year_birth < 1900 or patient_year_birth > 2026:
    print("Năm sinh không hợp lệ")

elif patient_day_sick < 0:
    print("Số ngày bệnh vô lý")

elif patient_temperature < 30 or patient_temperature > 45:
    print("Nhiệt độ cơ thể không hợp lệ")

else:
    if patient_temperature > 38 and patient_day_sick > 3:
        patient_status = "Nguy hiểm"
        print(patient_status)

    elif patient_temperature > 38:
        print("Sốt cao")

    elif patient_temperature > 37.5:
        print("Sốt nhẹ")

    else:
        print("Bình thường")

    if patient_status == "Nguy hiểm":
        if patient_age > 60:
            priority_level = "Cấp cứu"
        else:
            priority_level = "Ưu tiên cao"
    else:
        priority_level = "Bình thường"

    cost_level = "Cao" if total_price > 500000 else "Thấp"

    print(f"Tuổi bệnh nhân: {patient_age}")
    print(f"Tổng chi phí: {total_price}")
    print(f"Mức độ ưu tiên: {priority_level}")
    print(f"Mức chi phí: {cost_level}")