def menu():
    print(" QUẢN LÝ KHO HÀNG - GROCCERY STORE \n"+
          "1. Xem danh sách hàng tồn kho\n"+
          "2. Nhập thêm hàng hóa mới\n"+
          "3. Cập nhật số lượng tồn kho theo ID\n"+
          "4. Thoát chương trình")
    
def validate_input(prompt: str, input_type: str = "string"):
    while True:
        user_input = input(prompt)
        if not user_input:
            print("Dữ liệu không được để trống, Nhập lại!")
            continue
        if input_type == "int":
            try:
                value = int(user_input)
                if value < 0:
                    print("Dữ liệu phải là số nguyên dương!")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ, Nhập lại!")
                continue
        return user_input

def show_inventory(inventory_list):
    if not inventory_list:
        print("Kho hàng hiện đang trống!")
        return
    print("--- DANH SÁCH HÀNG TỒN KHO ---")
    print(f"{"ID":<8} | {"Tên hàng hóa":<25} | {"Số lượng tồn kho":<25}")
    for inventory in inventory_list:
        print(f"{inventory.get("id"):<8} | {inventory.get("name"):<25} | {inventory.get("quantity"):<25}")

def add_item(inventory_list):
    while True:
        id_store = validate_input("Nhập mã hàng hóa (ID): ").strip()
        for inventory in inventory_list:
            if (id_store.lower() == inventory.get("id").lower()):
                print("ID đang trùng, nhập lại")
                break
        else:
            name_store = validate_input("Nhập tên hàng hóa: ")
            quantity_store = validate_input("Nhập số lượng tồn kho: ","int")
            new_store = {"id":id_store,"name":name_store,"quantity":quantity_store}
            inventory_list.append(new_store)
            print("Thêm hàng hóa thành công")
            break

def update_quantity(inventory_list):
    if not inventory_list:
        print("Kho hàng hiện đang trống!")
        return
    print("--- CẬP NHẬT SỐ LƯỢNG TỒN KHO ---")
    id_store = validate_input("Nhập mã hàng hóa cần sửa: ").strip()
    for inventory in inventory_list:
        if (id_store.lower() == inventory.get("id").lower()):
            print(f"Tìm thấy hàng hóa: {inventory.get("name")} (Số lượng hiện tại: {inventory.get("quantity")})")
            quantity_store = validate_input("Nhập số lượng mới: ","int")
            inventory["quantity"] = quantity_store
            print("Cập nhật số lượng thành công!")
            break
    else:
        print(f"Không tìm thấy hàng hóa có mã {id_store}!")
            
def main():
    inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]
    while True:
        menu()
        choice = input("Mời bạn chọn chức năng (1-4): ")
        match choice:
            case "1":
                show_inventory(inventory)
            case "2":
                add_item(inventory)
            case "3":
                update_quantity(inventory)
            case "4":
                print("Thoát chương trình")
            case _:
                print("Lựa chọn không hợp lệ")
main()