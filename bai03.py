""" 
Input:
    Lựa chọn menu (chuỗi).
    Mã sản phẩm (chuỗi).
    Tên sản phẩm (chuỗi).
    Giá sản phẩm (số nguyên dương).
    Số lượng sản phẩm (số nguyên dương).

Output:
    Danh sách sản phẩm hiện có.
    Thông báo thêm, cập nhật, xóa thành công hoặc thất bại.
    Thông báo lỗi khi dữ liệu không hợp lệ.

Giải pháp:
    Sử dụng list để lưu danh sách sản phẩm.
    Mỗi sản phẩm được lưu bằng dictionary gồm: product_id, product_name, price, quantity.
    Dùng vòng lặp while True để hiển thị menu liên tục.
    ...

 """

#  Triển khai code:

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

while True:
    print(""" 
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
     """)
    
    choose = input("Nhập lựa chọn của bạn: ")
    if choose == "1":
        if product_list == []:
            print("Danh sách sản phẩm hiện đang trống")
        else:
            print("Danh sách sản phẩm hiện tại: \n")
            for index, product in enumerate(product_list):
                print(f"{index + 1}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")

    elif choose == "2":
        print("Danh sách sản phẩm hiện tại: \n")
        for index, product in enumerate(product_list):
            print(f"{index + 1}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")

        print()
        new_id = input("Nhập mã sản phẩm: ").strip().upper()
        flag = 1
        for product in product_list:
            if product["product_id"] == new_id:
                print("Mã sản phẩm bị trùng!")
                flag = 0
                break

        if flag == 1:
            new_name = input("Nhập tên sản phẩm: ")

            new_price = input("Nhập giá sản phẩm: ")
            if not new_price.isdigit() or int(new_price) <= 0:
                print("Giá sản phẩm không hợp lệ")
            else:
                new_price = int(new_price)

                new_quantity = input("Nhập số lượng sản phẩm: ")
                if not new_quantity.isdigit() or int(new_quantity) <= 0:
                    print("Số lượng không hợp lệ!")
                else:
                    new_quantity = int(new_quantity)
                    new_product = {
                        "product_id": new_id,
                        "product_name": new_name,
                        "price": new_price,
                        "quantity": new_quantity
                    }

                    product_list.append(new_product)
                    print("Thêm sản phẩm thành công!")

    elif choose == "3":
        print("Danh sách sản phẩm hiện tại: \n")
        for index, product in enumerate(product_list):
            print(f"{index + 1}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")
        
        print()
        update_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        flag_2 = 0
        for product in product_list:
            if product["product_id"] == update_id:
                flag_2 = 1
                update_name = input("Cập nhật tên sản phẩm: ")

                update_price = input("Cập nhật giá sản phẩm: ")
                if not update_price.isdigit() or int(update_price) <= 0:
                    print("Giá sản phẩm không hợp lệ")
                else:
                    update_price = int(update_price)

                    update_quantity = input("Nhập số lượng sản phẩm: ")
                    if not update_quantity.isdigit() or int(update_quantity) <= 0:
                        print("Số lượng không hợp lệ")
                    else:
                        update_quantity = int(update_quantity)
                        product["product_name"] = update_name
                        product["price"] = update_price
                        product["quantity"] = update_quantity
                        print("Đã cập nhật!")
                        break
                        
        if flag_2 == 0:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choose == "4":
        print("Danh sách sản phẩm hiện tại: \n")
        for index, product in enumerate(product_list):
            print(f"{index + 1}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")
        
        print()
        remove_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        flag_3 = 0
        for product in product_list:
            if product["product_id"] == remove_id:
                flag_3 = 1
                product_list.remove(product)
                print("Đã xóa thành công!")
                break

        if flag_3 == 0:
            print("Không tìm thấy mã sản phẩm cần xóa")

    elif choose == "5":
        print("Thoát chương trình.Sau đó dừng chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")