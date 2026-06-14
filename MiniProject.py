import logging

logging.basicConfig(
    filename="hathanh.log",
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

devices = [
    {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
    {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
]

def view_devices(devices_list):
    print("\n=== DANH SÁCH THIẾT BỊ GIÁM SÁT ===")
    print(f"{'Mã TB':<10}{'Vị trí':<25}{'Chỉ số cũ':<12}{'Chỉ số mới':<12}{'Trạng thái':<10}")
    print("-" * 70)
    for item in devices_list:
        print(f"{item['id']:<10}{item['location']:<25}{item['old_index']:<12}{item['new_index']:<12}{item['status']:<10}")
    print("-" * 70)

def update_smart(devices_list):
    while True:
        device_id = input("Nhập mã thiết bị cần cập nhật: ").upper().strip()

        target_device = None
        for item in devices_list:
            if item['id'] == device_id:
                target_device = item
                break
        
        if target_device is not None:
            while True:
                try:
                    old_index = int(input("Nhập chỉ số cũ: "))
                    new_index = int(input("Nhập chỉ số mới: "))

                    if old_index > new_index:
                        print("Chỉ số mới không được nhỏ hơn chỉ số cũ !! Vui lòng nhập lại.")
                        continue 

                    target_device['old_index'] = old_index
                    target_device['new_index'] = new_index
                    print("Cập nhật chỉ số thành công!")
                    break
                    
                except ValueError:
                    print("Lỗi dữ liệu! Chỉ số phải là số nguyên !! Vui lòng nhập lại.")
                    logging.info("Lỗi dữ liệu nhập chỉ số!")
            break 
        else:
            print("Mã không tồn tại !! Vui lòng nhập lại.")
            logging.info("Error: (ERR-01)")

def activate_overload_alert(devices_list):
    print("\n--- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO QUÁ TẢI ---")
    device_id = input("Nhập mã thiết bị muốn kích hoạt cảnh báo: ").upper().strip()
    
    found = False
    for item in devices_list:
        if item['id'] == device_id:
            item['status'] = 'Overload' 
            print(f" Đã kích hoạt trạng thái OVERLOAD cho thiết bị {device_id}!")
            found = True
            break
            
    if not found:
        print("Không tìm thấy mã thiết bị để kích hoạt cảnh báo!")

def calculate_energy_costs(devices_list):
    print("\n=== THỐNG KÊ LƯỢNG ĐIỆN & CHI PHÍ ===")
    total_kwh = 0
    PRICE_PER_KWH = 3000 
    
    print(f"{'Mã TB':<10}{'Tiêu thụ (kWh)':<18}{'Chi phí (VND)':<15}")
    print("-" * 45)
    
    for item in devices_list:
        kwh = item['new_index'] - item['old_index']
        cost = kwh * PRICE_PER_KWH
        total_kwh += kwh
        print(f"{item['id']:<10}{kwh:<18,}{cost:<15,}")
        
    total_cost = total_kwh * PRICE_PER_KWH
    print("-" * 45)
    print(f"TỔNG ĐIỆN NĂNG TIÊU THỤ: {total_kwh:,} kWh")
    print(f"TỔNG CHI PHÍ NĂNG LƯỢNG: {total_cost:,} VND")

def main():
    while True:
        print("\n==== SMART ENERGY MONITOR PHÒNG CƠ ĐIỆN ====")
        print("1. Xem danh sách thiết bị giám sát")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")
        print("============================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            view_devices(devices)
        elif choice == '2':
            update_smart(devices)
        elif choice == '3':
            activate_overload_alert(devices)
        elif choice == '4':
            calculate_energy_costs(devices)
        elif choice == '5':
            print("Đã thoát chương trình Smart Energy Monitor. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")

if __name__ == "__main__":
    main()