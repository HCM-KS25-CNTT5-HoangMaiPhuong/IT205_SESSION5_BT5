

while True:

    print("\n========== MENU ==========")
    print("1. Nhập dữ liệu và xem báo cáo")
    print("2. Hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":

        branch_count = int(input("Nhập số lượng chi nhánh: "))

        max_students = 0
        largest_branch = 0

        for branch in range(1, branch_count + 1):

            print(f"\n--- Chi nhánh {branch} ---")

            class_count = int(input("Nhập số lớp học: "))

            total_students = 0
            low_student_classes = []

            for classroom in range(1, class_count + 1):

                student_count = int(
                    input(f"Nhập số học viên lớp {classroom}: ")
                )

                while student_count < 0:
                    print("Số học viên không được âm!")
                    student_count = int(
                        input(f"Nhập lại số học viên lớp {classroom}: ")
                    )

                total_students += student_count

                if student_count < 10:
                    low_student_classes.append(classroom)

            print(f"Tổng số học viên chi nhánh {branch}: {total_students}")

            if total_students > max_students:
                max_students = total_students
                largest_branch = branch

            if len(low_student_classes) > 0:
                print("Các lớp có sĩ số dưới 10 học viên:")

                for classroom in low_student_classes:
                    print(f"- Lớp {classroom}")

            else:
                print("Không có lớp nào dưới 10 học viên.")


        print("\n===== KẾT QUẢ =====")
        print(
            f"Chi nhánh có nhiều học viên nhất là "
            f"chi nhánh {largest_branch}"
        )
        print(f"Tổng số học viên: {max_students}")

    elif choice == "2":

        print("\n===== HƯỚNG DẪN SỬ DỤNG =====")
        print("1. Chọn chức năng 1 để nhập dữ liệu.")
        print("2. Nhập số lượng chi nhánh.")
        print("3. Nhập số lớp học của từng chi nhánh.")
        print("4. Nhập số học viên của từng lớp.")
        print("5. Hệ thống sẽ tự động thống kê.")
        print("6. Số học viên không được nhập âm.")

    elif choice == "3":

        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 3.")