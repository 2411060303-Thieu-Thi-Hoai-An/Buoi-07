students = []


def add_student():
    print("\n--- THEM SINH VIEN ---")

    student_id = input("Nhap ma sinh vien: ")
    name = input("Nhap ho ten: ")
    age = int(input("Nhap tuoi: "))
    math = float(input("Nhap diem Toan: "))
    programming = float(input("Nhap diem Lap trinh: "))
    database = float(input("Nhap diem Co so du lieu: "))

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "math": math,
        "programming": programming,
        "database": database
    }

    students.append(student)

    print("Them sinh vien thanh cong!")


def calculate_average(student):
    return (
        student["math"]
        + student["programming"]
        + student["database"]
    ) / 3


def classify(average):
    if average >= 8:
        return "Gioi"
    elif average >= 6.5:
        return "Kha"
    elif average >= 5:
        return "Trung binh"
    else:
        return "Yeu"


def show_students():
    print("\n--- DANH SACH SINH VIEN ---")

    if len(students) == 0:
        print("Danh sach rong!")
        return

    for student in students:
        average = calculate_average(student)

        print("----------------------------")
        print("Ma SV:", student["id"])
        print("Ho ten:", student["name"])
        print("Tuoi:", student["age"])
        print("Diem Toan:", student["math"])
        print("Diem Lap trinh:", student["programming"])
        print("Diem Co so du lieu:", student["database"])
        print("Diem trung binh:", round(average, 2))
        print("Xep loai:", classify(average))


def search_student():
    print("\n--- TIM KIEM SINH VIEN ---")

    keyword = input("Nhap ma sinh vien hoac ten: ").lower()

    found = False

    for student in students:
        if (
            keyword in student["id"].lower()
            or keyword in student["name"].lower()
        ):
            average = calculate_average(student)

            print("----------------------------")
            print("Ma SV:", student["id"])
            print("Ho ten:", student["name"])
            print("Tuoi:", student["age"])
            print("Diem trung binh:", round(average, 2))
            print("Xep loai:", classify(average))

            found = True

    if not found:
        print("Khong tim thay sinh vien!")


def delete_student():
    print("\n--- XOA SINH VIEN ---")

    student_id = input("Nhap ma sinh vien can xoa: ")

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            print("Xoa sinh vien thanh cong!")
            return

    print("Khong tim thay sinh vien!")


def edit_student():
    print("\n--- SUA THONG TIN SINH VIEN ---")

    student_id = input("Nhap ma sinh vien can sua: ")

    for student in students:
        if student["id"] == student_id:

            student["name"] = input("Nhap ho ten moi: ")
            student["age"] = int(input("Nhap tuoi moi: "))
            student["math"] = float(input("Nhap diem Toan moi: "))
            student["programming"] = float(
                input("Nhap diem Lap trinh moi: ")
            )
            student["database"] = float(
                input("Nhap diem Co so du lieu moi: ")
            )

            print("Cap nhat thanh cong!")
            return

    print("Khong tim thay sinh vien!")


def main():
    while True:
        print("\n================================")
        print("     QUAN LY SINH VIEN")
        print("================================")
        print("1. Them sinh vien")
        print("2. Hien thi danh sach")
        print("3. Tim kiem sinh vien")
        print("4. Sua thong tin")
        print("5. Xoa sinh vien")
        print("6. Thoat")
        print("================================")

        choice = input("Chon chuc nang: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            show_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            edit_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Cam on ban da su dung chuong trinh!")
            break

        else:
            print("Lua chon khong hop le!")


main()