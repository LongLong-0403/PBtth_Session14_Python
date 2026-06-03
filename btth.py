grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def display_grades(book):
    if len(book) == 0:
        print("Danh sách học sinh trống")
        return

    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<8}|{'Tên Học Sinh':<20}|{'Điểm Toán':<12}|{'Điểm Anh':<10}|{'ĐTB'}")
    print("-" * 70)

    for student in book:
        math_score, english_score = student["info"]
        avg = (math_score + english_score) / 2

        print(
            f"{student['id']:<8}|"
            f"{student['name']:<20}|"
            f"{math_score:<12}|"
            f"{english_score:<10}|"
            f"{avg:.2f}"
        )

    print("-" * 70)


def add_student(book):
    while True:
        student_id = input("Nhập mã học sinh mới: ").strip().upper()

        existed = False
        for student in book:
            if student["id"] == student_id:
                existed = True
                break

        if existed:
            print(f"Lỗi: Mã học sinh {student_id} đã tồn tại!")
        else:
            break

    name = input("Nhập tên học sinh: ").strip()

    while True:
        try:
            math_score = float(input("Nhập điểm Toán: "))
            if 0 <= math_score <= 10:
                break
            print("Điểm từ 0-10")
        except:
            print("Dữ liệu không hợp lệ")

    while True:
        try:
            english_score = float(input("Nhập điểm Anh: "))
            if 0 <= english_score <= 10:
                break
            print("Điểm từ 0-10")
        except:
            print("Dữ liệu không hợp lệ")

    info = (math_score, english_score)

    book.append({
        "id": student_id,
        "name": name,
        "info": info
    })

    print(f"Thành công: Đã thêm học sinh {student_id}")


def update_scores(book):
    student_id = input("Nhập mã học sinh cần cập nhật: ").strip().upper()

    for student in book:
        if student["id"] == student_id:

            while True:
                try:
                    math_score = float(input("Nhập điểm Toán mới: "))
                    if 0 <= math_score <= 10:
                        break
                    print("Điểm từ 0-10")
                except:
                    print("Dữ liệu không hợp lệ")

            while True:
                try:
                    english_score = float(input("Nhập điểm Anh mới: "))
                    if 0 <= english_score <= 10:
                        break
                    print("Điểm từ 0-10")
                except:
                    print("Dữ liệu không hợp lệ")

            student["info"] = (math_score, english_score)

            print(f"Thành công: Đã cập nhật điểm cho {student_id}")
            return

    print("Không tìm thấy học sinh")


def delete_student(book):
    student_id = input("Nhập mã học sinh cần xóa: ").strip().upper()

    for index in range(len(book)):
        if book[index]["id"] == student_id:
            del book[index]
            print(f"Đã xóa học sinh {student_id}")
            return

    print("Không tìm thấy học sinh")


def display_menu():
    print("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
""")


def main():
    while True:
        display_menu()

        choice = input("Chọn chức năng (1-5): ")

        match choice:
            case "1":
                display_grades(grade_book)

            case "2":
                add_student(grade_book)

            case "3":
                update_scores(grade_book)

            case "4":
                delete_student(grade_book)

            case "5":
                print("Cảm ơn bạn đã sử dụng hệ thống")
                break

            case _:
                print("Lựa chọn không hợp lệ")


main()