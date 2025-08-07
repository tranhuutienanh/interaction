class Shift:
    def __init__(self, day, time):
        self.day = day
        self.time = time

    def __str__(self):
        return f"{self.day} - {self.time}"


class Employee:
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.shifts = [] 

    def assign_shift(self, shift):
        if isinstance(shift, Shift):
            self.shifts.append(shift)
        else:
            print("Ca làm không hợp lệ!")

    def __str__(self):
        shift_list = ', '.join(str(shift) for shift in self.shifts) or "Chưa có ca làm"
        return f"Nhân viên: {self.name} | Vị trí: {self.role} | Ca làm: {shift_list}"


class Store:
    def __init__(self, name):
        self.name = name
        self.employees = []  

    def add_employee(self, employee):
        if isinstance(employee, Employee):
            self.employees.append(employee)
        else:
            print("Không thể thêm nhân viên không hợp lệ!")

    def assign_employee(self, employee, shift):
        if employee in self.employees:
            employee.assign_shift(shift)
        else:
            print(f"Nhân viên {employee.name} không thuộc cửa hàng {self.name}!")

    def show_all_employees(self):
        print(f"\nDanh sách nhân viên tại cửa hàng {self.name}:")
        for emp in self.employees:
            print(emp)


def menu():
    store = Store("Cửa hàng A")
    while True:
        print("\n===== MENU QUẢN LÝ NHÂN VIÊN =====")
        print("1. Thêm nhân viên")
        print("2. Tạo ca làm")
        print("3. Gán ca làm cho nhân viên")
        print("4. Hiển thị danh sách nhân viên")
        print("0. Thoát")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            name = input("Nhập tên nhân viên: ")
            role = input("Nhập vị trí công việc: ")
            nv = Employee(name, role)
            store.add_employee(nv)
            print("Đã thêm nhân viên.")

        elif choice == "2":
            day = input("Nhập ngày làm (VD: Thứ 2): ")
            time = input("Nhập ca làm (Sáng/Chiều/Tối): ")
            shift = Shift(day, time)
            print(f"Đã tạo ca làm: {shift}")

        elif choice == "3":
            employee_name = input("Nhập tên nhân viên: ")
            day = input("Nhập ngày làm: ")
            time = input("Nhập ca làm: ")
            shift = Shift(day, time)
            store.assign_employee(employee_name, shift)
            print("Đã gán ca làm.")

        elif choice == "4":
            store.show_all_employees()

        elif choice == "0":
            print("Thoát chương trình.")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")


if __name__ == "__main__":
    menu()
