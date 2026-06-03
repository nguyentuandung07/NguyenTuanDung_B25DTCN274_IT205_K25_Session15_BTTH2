# Khởi tạo các biến toàn cục (Global Variables)
atm_vault_balance = 50000000  # Tiền mặt có sẵn trong máy: 50 triệu
user_account_balance = 10000000  # Số dư tài khoản: 10 triệu


def display_balances():
    """
    Hiển thị số dư tài khoản người dùng và lượng tiền mặt trong ATM (Debug).
    Không làm thay đổi giá trị của biến.
    """
    print("\n--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,.0f} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,.0f} VND")


def deposit_money(amount):
    """
    Xử lý nghiệp vụ nạp tiền vào tài khoản và cộng thêm tiền vật lý vào ATM.
    
    Args:
        amount (int/float): Số tiền người dùng muốn nạp.
        
    Returns:
        bool: True nếu giao dịch nạp tiền thành công.
    """
    global atm_vault_balance, user_account_balance
    
    user_account_balance += amount
    atm_vault_balance += amount
    return True


def check_withdrawal_rules(amount):
    """
    Kiểm tra các điều kiện trước khi cho phép rút tiền.
    Sử dụng biến local (fee) để tính toán tổng tiền bị trừ.
    
    Args:
        amount (int/float): Số tiền người dùng muốn rút.
        
    Returns:
        str: Trạng thái lỗi ("INSUFFICIENT_FUNDS", "ATM_OUT_OF_CASH") hoặc "OK".
    """
    fee = 1100  # Biến local: Phí giao dịch
    total_deduction = amount + fee
    
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
    
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
        
    return "OK"


def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Thực thi việc trừ tiền từ tài khoản người dùng và trừ tiền mặt trong ATM.
    
    Args:
        total_deduction (int/float): Tổng số tiền bị trừ khỏi tài khoản (đã bao gồm phí).
        amount_to_dispense (int/float): Số tiền mặt thực tế ATM phải nhả ra.
    """
    global atm_vault_balance, user_account_balance
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense


def main():
    """
    Hàm chính điều khiển luồng chương trình, giao diện người dùng và kiểm tra Edge Cases.
    """
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        
        try:
            choice = int(input("Vui lòng chọn giao dịch (1-4): "))
        except ValueError:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 4.")
            continue

        if choice == 1:
            display_balances()
            
        elif choice == 2:
            print("\n--- NẠP TIỀN ---")
            try:
                amount = float(input("Nhập số tiền muốn nạp: "))
                # Bẫy 2: Kiểm tra số âm hoặc bằng 0
                if amount <= 0:
                    print("Số tiền không hợp lệ.")
                else:
                    if deposit_money(amount):
                        print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,.0f} VND.")
            except ValueError:
                print("Vui lòng nhập định dạng số hợp lệ.")

        elif choice == 3:
            print("\n--- RÚT TIỀN ---")
            try:
                amount = float(input("Nhập số tiền cần rút: "))
                
                # Kiểm tra các Edge Cases (Bẫy dữ liệu) trước khi gọi hàm check_withdrawal_rules
                # Bẫy 2: Kiểm tra số âm hoặc bằng 0
                if amount <= 0:
                    print("Số tiền không hợp lệ.")
                    continue
                    
                # Bẫy 1: Số tiền phải là bội số của 50,000
                if amount % 50000 != 0:
                    print("Số tiền rút phải là bội số của 50,000.")
                    continue
                
                # Bắt đầu kiểm tra logic rút tiền
                status = check_withdrawal_rules(amount)
                
                if status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản không đủ để thực hiện (Bao gồm 1,100 VND phí).")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif status == "OK":
                    print("Giao dịch đang xử lý...")
                    fee = 1100
                    total_deduction = amount + fee
                    
                    # Gọi hàm thực thi rút tiền
                    execute_withdrawal(total_deduction, amount)
                    
                    print(f"Phí giao dịch: {fee:,.0f} VND")
                    print(f"Bạn đã rút thành công {amount:,.0f} VND.")
                    print(f"Số dư tài khoản còn lại: {user_account_balance:,.0f} VND.")
                    
            except ValueError:
                print("Vui lòng nhập định dạng số hợp lệ.")

        elif choice == 4:
            print("\nCảm ơn quý khách đã sử dụng dịch vụ!")
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")

# Gọi hàm main() để chạy chương trình
if __name__ == "__main__":
    main()