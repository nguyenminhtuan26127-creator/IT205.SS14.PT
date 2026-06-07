# PHÂN TÍCH VÀ THIẾT KẾ HÀM

# 1. Hàm calculate_average(student)
# ------------------------------------------
# Chức năng:
# - Tính điểm trung bình của 1 sinh viên
#
# Input:
# - student: dictionary chứa thông tin sinh viên
#
# Output:
# - float: điểm trung bình
#
# Pseudocode:
# - Lấy điểm toán
# - Lấy điểm lý
# - Lấy điểm hóa
# - Tính trung bình = (toán + lý + hóa) / 3
# - return điểm trung bình


# 2. Hàm get_rank(average_score)
# ------------------------------------------
# Chức năng:
# - Xếp loại học lực dựa vào điểm trung bình
#
# Input:
# - average_score: float
#
# Output:
# - string: học lực
#
# Pseudocode:
# - Nếu ĐTB >= 8:
#       return "Giỏi"
# - Nếu ĐTB >= 6.5:
#       return "Khá"
# - Nếu ĐTB >= 5:
#       return "Trung bình"
# - Ngược lại:
#       return "Yếu"


# 3. Hàm display_grades(records)
# ------------------------------------------
# Chức năng:
# - Hiển thị bảng điểm và học lực sinh viên
#
# Input:
# - records: list chứa danh sách sinh viên
#
# Output:
# - Không trả về dữ liệu
# - Chỉ in dữ liệu ra màn hình
#
# Pseudocode:
# - Kiểm tra danh sách có rỗng không
# - Nếu rỗng:
#       In thông báo không có dữ liệu
# - Ngược lại:
#       Duyệt từng sinh viên
#       Tính điểm trung bình
#       Xếp loại học lực
#       In thông tin sinh viên


# 4. Hàm update_student_score(records)
# ------------------------------------------
# Chức năng:
# - Cập nhật điểm thi sinh viên theo mã
#
# Input:
# - records: list chứa danh sách sinh viên
#
# Output:
# - Không trả về dữ liệu
# - Cập nhật trực tiếp dữ liệu trong list
#
# Pseudocode:
# - Nhập mã sinh viên
# - Chuẩn hóa mã bằng strip() và upper()
# - Tìm sinh viên trong danh sách
# - Nếu không tìm thấy:
#       In thông báo lỗi
# - Nếu tìm thấy:
#       Chọn môn học
#       Nhập điểm mới
#       Kiểm tra điểm hợp lệ
#       Cập nhật điểm
#       In thông báo thành công


# 5. Hàm generate_report(records)
# ------------------------------------------
# Chức năng:
# - Thống kê số lượng sinh viên đỗ/trượt
#
# Input:
# - records: list sinh viên
#
# Output:
# - Không trả về dữ liệu
# - In báo cáo thống kê
#
# Pseudocode:
# - Kiểm tra danh sách rỗng
# - Khởi tạo biến đếm pass_count và fail_count
# - Duyệt từng sinh viên
# - Tính điểm trung bình
# - Nếu ĐTB >= 5:
#       tăng pass_count
# - Ngược lại:
#       tăng fail_count
# - Tính phần trăm
# - In báo cáo


# 6. Hàm find_valedictorian(records)
# ------------------------------------------
# Chức năng:
# - Tìm sinh viên có điểm trung bình cao nhất
#
# Input:
# - records: list sinh viên
#
# Output:
# - Không trả về dữ liệu
# - In thông tin thủ khoa
#
# Pseudocode:
# - Kiểm tra danh sách rỗng
# - Gán sinh viên đầu tiên là thủ khoa tạm thời
# - Tính điểm trung bình lớn nhất
# - Duyệt các sinh viên còn lại
# - Nếu có ĐTB lớn hơn:
#       cập nhật thủ khoa mới
# - In thông tin thủ khoa


# 7. Hàm main()
# ------------------------------------------
# Chức năng:
# - Điều hướng toàn bộ chương trình
#
# Input:
# - Không có
#
# Output:
# - Điều khiển menu chương trình
#
# Pseudocode:
# - while True:
#       Hiển thị menu
#       Nhập lựa chọn
#
#       Nếu chọn 1:
#           gọi display_grades()
#
#       Nếu chọn 2:
#           gọi update_student_score()
#
#       Nếu chọn 3:
#           gọi generate_report()
#
#       Nếu chọn 4:
#           gọi find_valedictorian()
#
#       Nếu chọn 5:
#           Thoát chương trình
#
#       Ngược lại:
#           Báo lỗi lựa chọn không hợp lệ


# HỆ THỐNG QUẢN LÝ ĐIỂM RIKKEI ACADEMY
student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    average = (
        student["math"] +
        student["physics"] +
        student["chemistry"]
    ) / 3

    return average


def get_rank(average_score):
    if average_score >= 8:
        return "Giỏi"

    elif average_score >= 6.5:
        return "Khá"

    elif average_score >= 5:
        return "Trung bình"

    else:
        return "Yếu"


def display_grades(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")

    for index, student in enumerate(records, start=1):
        average = calculate_average(student)
        rank = get_rank(average)

        print(
            f"{index}. "
            f"[{student['student_id']}] "
            f"{student['name']} | "
            f"Toán: {student['math']} | "
            f"Lý: {student['physics']} | "
            f"Hóa: {student['chemistry']} | "
            f"ĐTB: {average:.2f} - {rank}"
        )

    print("---------------------------")


def update_student_score(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    student_id = input(
        "Nhập mã sinh viên cần cập nhật: "
    ).strip().upper()

    found_student = None

    for student in records:
        if student["student_id"] == student_id:
            found_student = student
            break

    if found_student is None:
        print(
            f"Không tìm thấy sinh viên mang mã "
            f"{student_id} trong hệ thống!"
        )
        return

    print("1. Toán")
    print("2. Lý")
    print("3. Hóa")

    subject_choice = input(
        "Chọn môn học (1-3): "
    )

    if subject_choice == "1":
        subject_key = "math"
        subject_name = "Toán"

    elif subject_choice == "2":
        subject_key = "physics"
        subject_name = "Lý"

    elif subject_choice == "3":
        subject_key = "chemistry"
        subject_name = "Hóa"

    else:
        print("Môn học không hợp lệ.")
        return

    while True:
        try:
            new_score = float(
                input("Nhập điểm mới: ")
            )

            if 0 <= new_score <= 10:
                found_student[subject_key] = new_score

                print(
                    f"Đã cập nhật điểm "
                    f"{subject_name} của sinh viên "
                    f"'{found_student['name']}' "
                    f"thành {new_score}."
                )

                break

            else:
                print(
                    "Điểm số không hợp lệ. "
                    "Vui lòng nhập từ 0 đến 10!"
                )

        except ValueError:
            print("Vui lòng nhập số hợp lệ.")


def generate_report(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total_students = len(records)

    pass_count = 0
    fail_count = 0

    for student in records:
        average = calculate_average(student)

        if average >= 5:
            pass_count += 1

        else:
            fail_count += 1

    pass_percent = (
        pass_count / total_students
    ) * 100

    fail_percent = (
        fail_count / total_students
    ) * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")

    print(f"Tổng số sinh viên: {total_students}")

    print(
        f"Số lượng qua môn "
        f"(ĐTB >= 5.0): "
        f"{pass_count} sinh viên "
        f"(Chiếm {pass_percent:.2f}%)"
    )

    print(
        f"Số lượng trượt "
        f"(ĐTB < 5.0): "
        f"{fail_count} sinh viên "
        f"(Chiếm {fail_percent:.2f}%)"
    )

    print("----------------------")


def find_valedictorian(records):
    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = records[0]
    highest_average = calculate_average(top_student)

    for student in records:
        average = calculate_average(student)

        if average > highest_average:
            highest_average = average
            top_student = student

    print("\n--- VINH DANH THỦ KHOA ---")

    print(
        f"Sinh viên: {top_student['name']} "
        f"(Mã: {top_student['student_id']})"
    )

    print(
        f"Điểm Trung Bình: "
        f"{highest_average:.2f}"
    )

    print(
        "Chúc mừng sinh viên đã đạt "
        "thành tích xuất sắc nhất khóa!"
    )

    print("--------------------------")


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    print("======================================================")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        display_grades(student_records)

    elif choice == "2":
        update_student_score(student_records)

    elif choice == "3":
        generate_report(student_records)

    elif choice == "4":
        find_valedictorian(student_records)

    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print(
            "Lựa chọn không hợp lệ, "
            "vui lòng nhập lại!"
        )