"""Chương trình menu dòng lệnh tra cứu kho trang sức PNJ. Chạy: python main.py"""
from kho_trang_suc import make_stock, check_code, find_item, add_item

def show_menu():
    print("===== PNJ - TRA CỨU KHO TRANG SỨC =====")
    print("1. Xem kho")
    print("2. Tra mã sản phẩm")
    print("3. Thêm sản phẩm")
    print("4. Thoát")

def main():
    items = make_stock()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == '1':
            for i, (code, name) in enumerate(items):
                print(f"{i}. {code} | {name}")
        elif choice == '2':
            code_raw = input("Mã sản phẩm: ")
            try:
                code = check_code(code_raw)
                pos, count = find_item(items, code)
                if pos is not None:
                    print(f"Tìm thấy {items[pos][0]} | {items[pos][1]} ở vị trí {pos} ({count} lần xét)")
                else:
                    print(f"Không có {code} ({count} lần xét)")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == '3':
            code_raw = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            try:
                code, pos = add_item(items, code_raw, name)
                print(f"Đã thêm {code} ở vị trí {pos}")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == '4':
            print(f"Kho có {len(items)} sản phẩm. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        print("\n[menu chính]")

if __name__ == "__main__":
    main()