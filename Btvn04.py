product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    select = input("""
===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====

1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
2. Bán sản phẩm cho khách hàng
3. Nhập thêm hàng vào kho
4. Xem báo cáo doanh thu
5. Thoát chương trình
""")

    match select:

        case "1":
            if len(product_list) < 1:
                print("Danh sách sản phẩm hiện đang trống.")
                continue

            print("Danh sách sản phẩm hiện tại:")
            for i, v in enumerate(product_list):

                if v["quantity"] == 0:
                    status = "Hết hàng"
                elif v["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f'{i+1}. Mã SP: {v["product_id"]} | Tên: {v["product_name"]} | Giá: {v["price"]} | Tồn kho: {v["quantity"]} | Đã bán: {v["sold"]} | Trạng thái: {status}'
                )

        case "2":
            try:
                product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
                quantity_buy = int(input("Nhập số lượng khách mua: ").strip())

                if quantity_buy <= 0:
                    print("Số lượng mua không hợp lệ")
                    continue

                index = next(
                    (i for i, v in enumerate(product_list)
                     if v["product_id"] == product_id),
                    -1
                )

                if index == -1:
                    print("Không tìm thấy sản phẩm cần bán")
                    continue

                if quantity_buy > product_list[index]["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                    continue

                product_list[index]["quantity"] -= quantity_buy
                product_list[index]["sold"] += quantity_buy

                total = quantity_buy * product_list[index]["price"]
                print(f"Bán hàng thành công. Khách cần thanh toán: {total}")

            except:
                print("Số lượng mua không hợp lệ")

        case "3":
            try:
                product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
                quantity_add = int(input("Nhập số lượng nhập thêm: ").strip())

                if quantity_add <= 0:
                    print("Số lượng nhập kho không hợp lệ")
                    continue

                index = next(
                    (i for i, v in enumerate(product_list)
                     if v["product_id"] == product_id),
                    -1
                )

                if index == -1:
                    print("Không tìm thấy sản phẩm cần nhập kho")
                    continue

                product_list[index]["quantity"] += quantity_add
                print("Nhập kho thành công")

            except:
                print("Số lượng nhập kho không hợp lệ")

        case "4":
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

            total_revenue = 0
            max_sold = -1
            best_product = None

            any_sold = False

            for i, v in enumerate(product_list):
                revenue = v["price"] * v["sold"]

                if v["sold"] > 0:
                    any_sold = True

                print(f'{i+1}. {v["product_name"]} | Đã bán: {v["sold"]} | Doanh thu: {revenue}')

                total_revenue += revenue

                if v["sold"] > max_sold:
                    max_sold = v["sold"]
                    best_product = v["product_name"]

            if not any_sold:
                print("Chưa có doanh thu phát sinh.")
                continue

            print(f"Tổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_product}")

        case "5":
            print("Thoát chương trình.")
            break

        case _:
            print('Lựa chọn không hợp lệ, vui lòng nhập lại!')