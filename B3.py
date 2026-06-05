patients = [
	["BN001", "Nguyen Van A", "nam", "viem phoi"],
	["BN002", "Tran Thi B", "nu", "sot xuat huyet"]
]

def find_patient_index(patient_list, id):
    for p in patient_list:
        if p[0] == id:
            return patient_list.index(p)
    return -1

def id_process():
    while True:
        id = input("Nhập mã bệnh nhân: ").strip().upper()
        if id == "":
            print("ID không được để trống, vui lòng nhập lại!")
            continue
        
        index = find_patient_index(patients,id)
        if index != -1:
            print("Đã trùng mã!")
            continue

        return id
    
def name_process():
    while True:
        name = input("Nhập tên bệnh nhân: ").strip().title()
        if name == "":
            print("Tên không được để trống, vui lòng nhập lại!")
            continue
        
        return name
    
def diagnosis_process():
    while True:
        diagnosis = input("Nhập chẩn đoán bệnh nhân: ").strip().lower()
        if diagnosis == "":
            print("Chẩn đoán không được để trống, vui lòng nhập lại!")
            continue

        return diagnosis
    
def gender_process():
    while True:
        gender = input("Nhập giới tính bệnh nhân(Nam/Nu): ").strip().lower()
        if gender == "":
            print("Giới tính không được để trống!")
            continue
        elif gender != "nam" and gender != "nu":
            print("Giới tính không hợp lệ, vui lòng nhập lại!")
            continue

        return gender

def display_patients(patient_list):
    if len(patients) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị")
        return
    
    print("---- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    for i,p in enumerate(patient_list, start= 1):
        print(f"{i}. Mã: {p[0]:<5} | Tên: {p[1]:<20} | Giới tính: {p[2]:<3} | Bệnh: {p[3]:<15}")

def add_patient(patient_list):
    while True:
        id = id_process()
        name = name_process()
        gender = gender_process()
        diagnosis = diagnosis_process()

        patient_list.append([id, name, gender, diagnosis])
        print("Tiếp nhận bệnh nhân thành công!")
        return



def update_diagnosis(patient_list):
    while True:
        id = input("Nhập mã bệnh nhân: ").strip().upper()
        if id == "":
            print("ID không được để trống, vui lòng nhập lại!")
            continue
            
        index = find_patient_index(patients,id)
        if index == -1:
            print(f"Không tìm thấy hồ sơ mang mã [{id}]!")
            return
        
        print(f"""
Tìm thấy bệnh nhân: {patient_list[index][1]}
Chẩn đoán hiện tại: {patient_list[index][3]}
""")
        
        new_diagnosis = diagnosis_process()
        patient_list[index][3] = new_diagnosis
        print("Cập nhật chẩn đoán bệnh thành công!")
        return


def search_by_disease(patient_list):
    count = 0
    flag = 0
    while True:
        keyword = input("Nhập từ khóa tên bệnh: ").strip().lower()
        if keyword == "":
            print("Từ khoá không được rỗng!")
            continue


        for i,p in enumerate(patient_list):
            if keyword in p[3]:
                print(f"{i}. Mã: {p[0]:<5} | Tên: {p[1]:<20} | Giới tính: {p[2]:<3} | Bệnh: {p[3]:<15}")
                count += 1
                flag = 1

        if flag == 0:
            print("Không tìm thấy bệnh nhân nào phù hợp.")
            return
        
        print(f"Có tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")
        return

def main ():
    menu = {
        1: display_patients,
        2: add_patient,
        3: update_diagnosis,
        4: search_by_disease,
        5: lambda: exit("Thoát chương trình!")
    }

    while True:
        choice = input(f"""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
Nhập lựa chọn của bạn:
    """).strip()
        
        if not choice.isdigit() :
            print("Lựa chọn phải là số!")
            continue

        choice = int(choice)

        if choice in menu:
            menu[choice](patients)

        else:
            print("Không hợp lệ!")

if __name__ == "__main__":
    main()