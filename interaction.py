class Product():
    def __init__(self, name, price):
        self.name = str(name)
        self.price = int(price)

    def get_info(self):
        print(f"Tên: {self.name}, Giá: {self.price}")


class Customer():
    def __init__(self, name):
        self.name = str(name)
        self.cart = []
    
    def add_to_cart(self, product):
            self.cart.append(product)
            print(f"Đã thêm {product.name} vào giỏ hàng.")

    def checkout(self):
        total = 0
        if not self.cart:
            print("Xe đẩy rỗng")
        for i in self.cart:
            total += i.price
            print(f"Tổng giá: {total}")

class Store():
    def __init__(self):
        self.inventory = []

    def add_product(self, new_item):
        self.inventory.append(new_item)

    def list_products(self):
        for i, product in enumerate(self.inventory, start=1):
            print(f"{i}. ", end=" ")
            product.get_info()

    def find_product(self, name):
        for product in self.inventory:
            if product.name.lower() == name.lower():
                return product
        return None


def menu():
    store = Store()
    store.add_product(Product("Gà", 70000))
    store.add_product(Product("Bò", 150000))
    store.add_product(Product("Heo", 100000))

    customer = Customer("Anh")

    while True:
        print("\n----- MENU -----")
        print("1. Hiển thị danh sách cửa hàng")
        print("2. Thêm món hàng vào giỏ")
        print("3. Tính tiền")
        print("4. Tìm sản phẩm")
        print("5. Thêm đồ vào cửa hàng")
        print("6. Thoát")

        chon = input("Chọn chức năng: ")

        if chon == "1":
            store.list_products()
        elif chon == "2":
            ten = input("Nhập tên sản phẩm muốn mua: ")
            product = store.find_product(ten)
            if product:
                customer.add_to_cart(product)
            else:
                print("Không tìm thấy sản phẩm.")
        elif chon == "3":
            customer.checkout()
        elif chon == "4":
            ten = input("Nhập tên sản phẩm muốn tìm: ")
            product = store.find_product(ten)
            if product:
                print("Tìm thấy sản phẩm:")
                product.get_info()
            else:
                print("Không tìm thấy sản phẩm.")
        elif chon == "5":
            ten_sp = input("Nhập tên sản phẩm: ")
            gia_sp = int(input("Nhập giá sản phẩm"))
            sp = Product(ten_sp, gia_sp)
            store.add_product(sp)
            print(f"Đã thêm sản phẩm: {ten_sp}, Giá: {gia_sp}")
        elif chon == "6":
            print("Cảm ơn bạn đã sử dụng chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng thử lại.")

menu()
