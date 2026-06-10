

def menu():
    print(
"""
=======================================
    QUẢN LÝ KHO HÀNG - GROCERY STORE
=======================================
1. Xem danh sách hàng tồn kho
2. Nhập thêm hàng hóa mới
3. Cập nhật số lượng tồn kho theo ID
4. Thoát chương trình
=======================================
""")

def valuedate(promt:'str',type:'str'):
    while True:
        user_input = input(promt)
        if  not user_input:
            print('Mã hàng hóa không được để trống')
            continue
        if type == 'int':
            try:
                value = int(user_input)
                if value <= 0:
                    print("Dữ liệu không được là số âm! Nhập lại")
                    continue
                return value
            except ValueError:
                print("Dữ liệu không hợp lệ! Nhập lại")
                continue
        return user_input


def show_inventory(inventory_list):
    if not inventory_list:
        print("Danh sách không được để trống!")
        return
    
    print("===== Danh sách hàng tồn kho =====")
    print(f"{'id':<15} | {'Tên hàng hóa':<25} | {'Số lượng tồn':<25}")
    
    for value in inventory_list:
        print(f"{value['id']:<15} | {value['name']:<25} | {value['quantity']:<25}")

def  add_item(inventory_list):
    input_id = valuedate('Nhập mã hàng hóa(ID): ','str')
    input_name = input('Nhập tên hàng hóa: ')
    input_quanity = valuedate('nhập số lượng hàng hóa: ','int')
    new_pro ={
        'id': input_id, 'name': input_name, 'quantity': input_quanity
    }
    inventory_list.append(new_pro)
    print("Thêm hàng hóa vào kho thành công")

def update_item(inventory_list):
    input_update_id = valuedate('Nhập mã hàng hóa cần sửa: ','str')
    flag= True
    for index,value in enumerate(inventory_list):
        if input_update_id == inventory_list[index]['id']:
            print(f'Tìm thấy hàng hóa: {value.get('name')}:{value.get('quantity')}')
            new_quantity = int(input('Nhập số lượng mới: '))
            inventory_list[index]['quantity'] = new_quantity
            print('Cập nhập số lượng thành công')
            flag = False

            
    if flag:
        print(f'Không tìm thấy hàng hóa có mã{input_update_id}')
        print("thoát")
        return
    

def main():
    inventory_list = [
        {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
        {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
    ]
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn (1-4): ")
        match choice:
            case "1":
                show_inventory(inventory_list)
            case "2":
                add_item(inventory_list)
            case "3":
                update_item(inventory_list)
            case "4":
                print("Thoát chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")


main()