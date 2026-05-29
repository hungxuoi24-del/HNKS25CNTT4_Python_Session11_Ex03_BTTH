product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

choice = 0

while choice != 5:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY=====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã: ")
    print("5. Thoát chương trình")
    choice = int(input("Nhập lựa chọn của bạn (1-5): "))

    match choice:
        # CHỨC NĂNG 1:
        case 1:
            print("\nDanh sách sản phẩm hiện có")
            for index, product in enumerate(product_list, start = 1):
                print(f"{index}. Mã SP: {product["product_id"]} | Tên: {product["product_name"]} | Giá: {product["price"]} | Số lượng: {product["quantity"]}")

        # CHỨC NĂNG 2:
        case 2:
            # Mã Sp
            while True:
                product_id = input("\nNhập mã sản phẩm: ").strip().upper()
                if not product_id:
                    print("Mã sản phẩm không được để trống!")
                    continue

                for product in product_list:
                    if product["product_id"] == product_id:
                        print("Mã sản phẩm trùng! vui lòng nhập lại")
                else:
                    break

            # Tên SP
            product_name = input("Nhập tên sản phẩm: ").strip()
            # Giá sản phẩm  
            while True:
                price = float(input("Nhập giá sản phẩm: "))
                if price <= 0:
                    print("Giá sản phẩm không hợp lệ!")
                else:
                    break
            
            # Số lượng 
            while True:
                quantity = int(input("Nhập số lượng sản phẩm: "))
                if quantity < 0:
                    print("Lỗi! số lượng sản phẩm không hợp lệ")
                else: 
                    break
            
            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            }

            product_list.append(new_product)
            print("Thêm sản phẩm thành công")
        
        # CHỨC NĂNG 3:
        case 3:
            product_id = input("\nNhập mã sản phẩm cần cập nhật: ").strip().upper()
            for product in product_list:
                if product["product_id"] == product_id:

                    new_name = input("Cập nhật tên sản phẩm: ").strip()
                    product['product_name'] = new_name

                    while True:
                        new_price = float(input("Cập nhật giá sản phẩm: "))
                        if new_price < 0:
                            print("Giá cập nhật ko hợp lệ! Vui lòng nhập lại giá cập nhật ")
                        else:
                            product["price"] = new_price
                            break
                    
                    while True:
                        new_quantity = int(input("Cập nhật số lượng tồn kho: "))
                        if new_quantity < 0:
                            print("Số lượng tồn kho cập nhật không hợp lệ! Vui lòng nhập lại")
                        else:
                            product["quantity"] = new_quantity
                            break
                
                    print("Cập nhật thông tin sản phẩm thành công")
                    break

            else: 
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
        
        # CHỨC NĂNG 4:
        case 4:
            while True:
                product_id = input("\nNhập mã sản phẩm cần xóa: ").strip().upper()
                if not product_id:
                    print("Mã sản phẩm không được để trống!")
                else:
                    break
            
            for product in product_list:
                if product["product_id"] == product_id:
                    product_list.remove(product)
                    print("Xóa sản phẩm thành công")
                    break
            else:
                print("Không tìm thấy mã sản phẩm cần xóa!")
                
        # CHỨC NĂNG 5:
        case 5:
            print("\nThoát chương trình.")
        case _:
            print("\nLựa chọn không hợp lệ! Vui lòng nhập lại lựa chọn")
                    
            

            

            

            
        

            

            
                        







                



