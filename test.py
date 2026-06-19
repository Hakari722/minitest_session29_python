class Product:
    def __init__(self, product_id, name, price, quantity_sold, discount):
        self.id = product_id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount

        self.total_revenue = 0
        self.revenue_type = ""

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        if revenue < 0:
            revenue = 0
        self.total_revenue = revenue

    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"


class ProductManager:
    def __init__(self):
        self.products = []

    def find_product_by_id(self, product_id):
        for product in self.products:
            if product.id == product_id:
                return product
        return None

    def add_product(self):
        while True:
            product_id = input("Nhập mã sản phẩm: ").strip()
            if not product_id:
                print("Mã sản phẩm không được rỗng!")
                continue
            if self.find_product_by_id(product_id):
                print("Mã sản phẩm đã tồn tại!")
                continue
            break

        while True:
            name = input("Nhập tên sản phẩm: ").strip()
            if not name:
                print("Tên sản phẩm không được rỗng!")
                continue
            break

        while True:
            try:
                price = float(input("Nhập giá bán: "))
                if price < 0:
                    print("Giá bán phải >= 0!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!")

        while True:
            try:
                quantity_sold = int(input("Nhập số lượng đã bán: "))
                if quantity_sold < 0 or quantity_sold > 10000:
                    print("Số lượng phải từ 0 đến 10000!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!")

        while True:
            try:
                discount = float(input("Nhập giảm giá: "))
                if discount < 0:
                    print("Giảm giá phải >= 0!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!")

        product = Product(product_id, name, price, quantity_sold, discount)
        self.products.append(product)
        print("Thêm sản phẩm thành công.")

    def show_all(self): 
        if not self.products: 
            print("Danh sách sản phẩm đang rỗng!") 
            return 
        print(f'{"Mã SP":<10} {"Tên sản phẩm":<25} {"Giá bán":<15} ' f'{"SL bán":<10} {"Giảm giá":<15} ' f'{"Doanh thu":<15} {"Loại"}')
        for product in self.products: 
            print(f'{product.id:<10} ' f'{product.name:<25} ' f'{product.price:<15,.0f} ' f'{product.quantity_sold:<10} ' f'{product.discount:<15,.0f} ' f'{product.total_revenue:<15,.0f} ' f'{product.revenue_type}')

    def update_product(self):
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip()
        product = self.find_product_by_id(product_id)
        
        if not product:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return

        while True:
            try:
                price = float(input("Nhập giá bán mới: "))
                if price < 0:
                    print("Giá bán phải >= 0!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!")

        while True:
            try:
                quantity_sold = int(input("Nhập số lượng bán mới: "))
                if quantity_sold < 0 or quantity_sold > 10000:
                    print("Số lượng phải từ 0 đến 10000!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!")

        while True:
            try:
                discount = float(input("Nhập giảm giá mới: "))
                if discount < 0:
                    print("Giảm giá phải >= 0!")
                    continue
                break
            except ValueError:
                print("Dữ liệu không hợp lệ!")

        product.price = price
        product.quantity_sold = quantity_sold
        product.discount = discount
        product.calculate_revenue()
        product.classify_revenue()
        print("Cập nhật sản phẩm thành công!")

    def delete_product(self):
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip()
        product = self.find_product_by_id(product_id)
        
        if not product:
            print("Không tìm thấy sản phẩm cần xóa!")
            return
            
        confirm = input(f"Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip().lower()
        if confirm == 'y':
            self.products.remove(product)
            print("Xóa sản phẩm thành công!")
        elif confirm == 'n':
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ")

  
    def search_product(self):
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()
        found_products = []
        
        for product in self.products:
            if keyword in product.name.lower():
                found_products.append(product)
                
        if not found_products:
            print("Không tìm thấy sản phẩm phù hợp!")
            return
            
        print(f'{"Mã SP":<10} {"Tên sản phẩm":<25} {"Giá bán":<15} ' f'{"SL bán":<10} {"Giảm giá":<15} ' f'{"Doanh thu":<15} {"Loại"}')
        for product in found_products:
            print(f'{product.id:<10} ' f'{product.name:<25} ' f'{product.price:<15,.0f} ' f'{product.quantity_sold:<10} ' f'{product.discount:<15,.0f} ' f'{product.total_revenue:<15,.0f} ' f'{product.revenue_type}')

    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return   
        stats = {"Thấp": 0, "Trung bình": 0, "Khá": 0, "Cao": 0}
        for product in self.products:
            if product.revenue_type in stats:
                stats[product.revenue_type] += 1        
        print(f'{"Phân loại doanh thu":<25} {"Số lượng sản phẩm"}')
        for r_type, count in stats.items():
            print(f'{r_type:<25} {count}')

manager = ProductManager()

while True:
    choice = input("""
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn: """)
    
    match choice:
        case "1":
            manager.show_all()
        case "2":
            manager.add_product()
        case "3":
            manager.update_product() 
        case "4":
            manager.delete_product() 
        case "5":
            manager.search_product() 
        case "6":
            manager.statistics()     
        case "7":
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
            break
        case _:
            print("Lựa chọn không hợp lệ")