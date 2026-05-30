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
    choice = input("Nhập lựa chọn của bạn:")
    if not choice.isdigit():
        print("Vui lòng chọn lựa chọn 1-5")
        continue

    choice = int(choice)
    match choice:
        case 1:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list):
                print(f"{index + 1}. Mã SP: {product['product_id']:10} | Tên: {product['product_name']:20} | Giá: {product['price']:10} | Số lượng: {product['quantity']}")
        case 2:
            new_id = input("Nhập mã sản phẩm: ").strip().upper()
            if new_id in [product['product_id'] for product in product_list]:
                print("Mã sản phẩm bị trùng, vui lòng nhập lại")
                continue
            new_name = input("Nhập tên sản phẩm: ")
            new_price = int(input("Nhập giá sản phẩm: "))
            new_quantity = int(input(" Nhập số lượng sản phẩm: "))
            product_list.append({
                "product_id": new_id,
                "product_name": new_name,
                "price": new_price,
                "quantity": new_quantity
            })
            print("Sản phẩm đã được thêm thành công")

        case 3:
            input_id_fix = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            if input_id_fix in [product['product_id'] for product in product_list]:
                for product in product_list:
                    if product["product_id"] == input_id_fix:
                        new_name = input("Tên mới của sản phẩm: ")
                        try :
                            new_price = int(input("Giá mới của sản phẩm: "))
                        except ValueError:
                            print("Giá là số, vui lòng nhập lại")
                            continue
                        try:
                            new_quantity = int(input("Số lượng mới của sản phẩm: "))
                        except ValueError:
                            print("Số lượng là số, vui lòng nhập lại")
                            continue
                        product["product_name"] = new_name
                        product["price"] = new_price
                        product["quantity"] = new_quantity
                        print("Cập nhật thành công!")
            else:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
        case 4:
            input_id_del = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            if input_id_del in [product["product_id"] for product in product_list]:
                for product in product_list:
                    if product["product_id"] == input_id_del:
                        product_list.remove(product)
            else:
                print("Không tìm thấy mã sản phẩm cần xoá!")


        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn khôgn hợp lệ, vui lòng chọn lại")