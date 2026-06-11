import logging

class ItemNotFoundError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}
current_order = []

def view_menu():
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, item in DRINK_MENU.items():
        print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")

def add_to_order(drink_code, quantity):
    drink_code = drink_code.strip().upper()
    if drink_code not in DRINK_MENU:
        raise ItemNotFoundError
    if quantity <= 0:
        raise InvalidQuantityError
    current_order.append({
        "code": drink_code,
        "quantity": quantity
    })
    logging.info(
        f"Added {quantity} of {drink_code} to order"
    )

def calculate_total():
    total = 0
    for item in current_order:
        total += (
            DRINK_MENU[item["code"]]["price"]
            * item["quantity"]
        )
    return total

def view_order():
    if not current_order:
        print(
            "Giỏ hàng trống, vui lòng chọn món (Chức năng 2)."
        )
        return
    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    for item in current_order:
        drink = DRINK_MENU[item["code"]]

        print(
            f"{drink['name']} x {item['quantity']} = "
            f"{drink['price'] * item['quantity']:,} VNĐ"
        )
    print(
        f"\nTổng tiền cần thanh toán: "
        f"{calculate_total():,} VNĐ"
    )

def checkout():
    if not current_order:
        print(
            "Giỏ hàng trống, vui lòng chọn món (Chức năng 2)."
        )
        return
    total = calculate_total()
    confirm = input(
        f"Xác nhận thanh toán {total:,} VNĐ? (y/n): "
    )
    if confirm.lower() == "y":
        current_order.clear()
        logging.info("Checkout successful")
        print("Thanh toán thành công.")
    elif confirm.lower() == "n":
        print("Đã hủy thao tác thanh toán.")
    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")

while True:

    choice = input("""
========== HIGHLANDS MINI POS ==========
1. Xem thực đơn
2. Thêm món vào giỏ
3. Xem giỏ hàng & Tính tổng tiền
4. Thanh toán & Xóa giỏ hàng
5. Thoát ca làm việc
========================================
Chọn chức năng (1-5): """)

    match choice:
        case "1":
            view_menu()
        case "2":
            try:
                code = input("Nhập mã đồ uống: ")
                quantity = int(
                    input("Nhập số lượng: ")
                )
                add_to_order(code, quantity)
                print("Đã thêm vào giỏ hàng.")
            except ValueError:
                print(
                    "Vui lòng nhập số lượng là một số nguyên!"
                )
                logging.error(
                    "ValueError - Invalid quantity input"
                )
            except ItemNotFoundError:
                print(
                    "Mã đồ uống không hợp lệ!"
                )
                logging.warning(
                    f"ItemNotFoundError - Code: {code}"
                )
            except InvalidQuantityError:
                print(
                    "Số lượng phải lớn hơn 0!"
                )
                logging.warning(
                    f"InvalidQuantityError - Quantity: {quantity}"
                )
        case "3":
            view_order()
        case "4":
            checkout()
        case "5":
            logging.info(
                "Cashier logged out. System shutdown."
            )
            print("Đã thoát ca làm việc.")
            break
        case _:
            print("Vui lòng chọn từ 1-5.")