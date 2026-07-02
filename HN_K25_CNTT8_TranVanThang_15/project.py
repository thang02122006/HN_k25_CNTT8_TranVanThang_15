
class BackAccount:
    def __init__(self,id,owner_name,bank_name,initial_balance,deposit_amount,withdraw_amount,transaction_fee):
        self.__id = id
        self.__owner_name = owner_name
        self.__bank_name = bank_name
        self.__initial_balance = initial_balance
        self.__deposit_amount = deposit_amount
        self.__withdraw_amount = withdraw_amount
        self.__transaction_fee = transaction_fee
        self.__final_balance = 0
        self.__balance_type = ""
        self.calculate_final_balance()
        self.classify_balance()
    @property
    def id(self):
        return self.__id
    @property
    def owner_name(self):
        return self.__owner_name
    @property
    def bank_name(self):
        return self.__bank_name
    @property
    def initial_balance(self):
        return self.__initial_balance
    @property
    def deposit_amount(self):
        return self.__deposit_amount
    @property
    def withdraw_amount(self):
        return self.__withdraw_amount
    @property
    def transaction_fee(self):
        return self.__transaction_fee
    @property
    def final_balance(self):
        return self.__final_balance
    @property
    def balance_type(self):
        return self.__balance_type
    @initial_balance.setter
    def initial_balance(self,new_initial_balance):
        if new_initial_balance >= 0:
            self.__initial_balance = new_initial_balance
    @deposit_amount.setter
    def deposit_amount(self,new_deposit_amount):
        if new_deposit_amount >= 0:
            self.__deposit_amount = new_deposit_amount
    @withdraw_amount.setter
    def withdraw_amount(self, new_withdraw_amount):
        if new_withdraw_amount >= 0:
            self.__withdraw_amount = new_withdraw_amount
    @transaction_fee.setter
    def transaction_fee(self,new_transaction_fee):
        if new_transaction_fee >= 0:
            self.__transaction_fee = new_transaction_fee
    def calculate_final_balance(self):
        final = self.__initial_balance + self.__deposit_amount - self.__withdraw_amount - self.__transaction_fee

        self.__final_balance = final
    def classify_balance(self):
        if self.__final_balance < 0:
            self.__balance_type = "Âm"
        elif self.__final_balance < 5000000:
            self.__balance_type = "Thấp"
        elif self.__final_balance <= 50000000:
            self.__balance_type = "Trung bình"
        else:
            self.__balance_type = "Cao"
class BankAccountManager:
    def __init__(self):
        self.accounts = []
    def show_all(self):
        if len(self.accounts) == 0:
            print("Danh sách tài khoản đang rỗng!")
            return
        print("-" * 300)
        print(f"{'Mã TK':<10}{'Tên chủ TK':<35}{'Tên ngân hàng':<35}{'số dư ban đầu':<20}{'số tiền nạp':<20}{'Số tiền rút':<20}{'Phí giao dịch':<20}{'Số dư cuối kỳ':<20}{'Phân loại'}")
        print("-" * 100)
        for account in self.accounts:
            print(f"{account.id:<10}"
            f"{account.owner_name:<35}"
            f"{account.bank_name:<35}"
            f"{account.initial_balance:<20}"
            f"{account.deposit_amount:<20}"
            f"{account.withdraw_amount:<20}"
            f"{account.transaction_fee:<20}"
            f"{account.final_balance:<20}"
            f"{account.balance_type}")
    def add_account(self):
        id = input("Mời bạn nhập mã tài khoản mới: ").strip().upper()
        if id == "":
            print("Mã tài khoản không được rỗng! Kết thúc")
            return
        for account in self.accounts:
            if id == account.id:
                print("Mã tài khoản không được trùng! Kết thúc")
                return
        owner_name = input("MỜi bạn nhập tên chủ tài khoản mới: ").strip().title()
        if owner_name == "":
            print("Tên chủ tài khoản không được trống! Kết thúc")
            return
        bank_name = input("MỜi bạn nhập tên ngân hàng mới: ").strip().title()
        if bank_name == "":
            print("Tên ngân hàng không được trống! Kết thúc")
            return
        initial_balance = input("Mời bạn nhập số dư ban đầu: ").strip()
        if initial_balance.isdigit():
            initial_balance = int(initial_balance)
        else:
            print("Số dư ban đầu không hợp lệ!")
            return
        deposit_amount = input("Mời bạn nhập số tiền nạp: ").strip()
        if deposit_amount.isdigit() and int(deposit_amount) >= 0:
            deposit_amount = int(deposit_amount)
        else:
            print("Số tiền nạp không hợp lệ!")
            return
        withdraw_amount = input("Mời bạn nhập số tiền rút: ").strip()
        if withdraw_amount.isdigit() and int(withdraw_amount) >= 0:
            withdraw_amount = int(withdraw_amount)
        else:
            print("Số tiền rút không hợp lệ!")
            return
        transaction_fee = input("Mời bạn nhập phí giao dịch: ").strip()
        if transaction_fee.isdigit() and int(transaction_fee) >= 0:
            transaction_fee = int(transaction_fee)
        else:
            print("Phí giao dịch không hợp lệ không hợp lệ!")
            return
        account = BackAccount(id,owner_name,bank_name,initial_balance, deposit_amount,withdraw_amount,transaction_fee)
        self.accounts.append(account)
        print("Thêm thành công!")
    def update_account(self):
        id = input("Mời bạn nhập mã cần sửa: ").strip().upper()
        if id == "":
            print("Mã tài khoản không hợp lệ!")
            return
        for account in self.accounts:
            if id == account.id:
                initial_balance = input("Mời bạn nhập số dư ban đầu: ").strip()
                if initial_balance.isdigit():
                    initial_balance = int(initial_balance)
                else:
                    print("Số dư ban đầu không hợp lệ!")
                    return
                deposit_amount = input("Mời bạn nhập số tiền nạp: ").strip()
                if deposit_amount.isdigit() and int(deposit_amount) >= 0:
                    deposit_amount = int(deposit_amount)
                else:
                    print("Số tiền nạp không hợp lệ!")
                    return
                withdraw_amount = input("Mời bạn nhập số tiền rút: ").strip()
                if withdraw_amount.isdigit() and int(withdraw_amount) >= 0:
                    withdraw_amount = int(withdraw_amount)
                else:
                    print("Số tiền rút không hợp lệ!")
                    return
                transaction_fee = input("Mời bạn nhập phí giao dịch: ").strip()
                if transaction_fee.isdigit() and int(transaction_fee) >= 0:
                    transaction_fee = int(transaction_fee)
                else:
                    print("Phí giao dịch không hợp lệ không hợp lệ!")
                    return
                account.initial_balance = initial_balance
                account.deposit_amount = deposit_amount
                account.withdraw_amount = withdraw_amount
                account.transaction_fee = transaction_fee
                account.calculate_final_balance()
                account.classify_balance()
                print("cập nhật thành công!")
                return
        print("Không tìm thấy mã cần cập nhật!")
    def delete_account(self):
        id = input("Mời bạn nhập mã cần xóa: ").strip().upper()
        if id == "":
            print("Mã tài khoản không hợp lệ!")
            return
        for account in self.accounts:
            if id == account.id:
                check = input("Bạn có muốn chắc muốn xóa tài khoản này không?(Y/N): ").strip()
                if check == "y" or check == "Y":
                    self.accounts.remove(account)
                    print("Xóa tài khoản thành công!")
                    return
                elif check == "n" or check == "N":
                    print("Hủy thao tác xóa!")
                    return
                else:
                    print("Lựa chọn không hơp lệ!")
                    return
        print("Không tìm thấy mã cần xóa!")
        return
    def search_account(self):
        name = input("Mời bạn nhập tên chủ tài khoản hặc tên ngân hàng cần tìm: ").strip().lower()
        if name == "":
            print("Tên chủ tài khoản hặc tên ngân hàng không hợp lệ!")
            return
        found = False
        for account in self.accounts:
            if name in account.owner_name.lower():
                print("-" * 300)
                print(f"{'Mã TK':<10}{'Tên chủ TK':<35}{'Tên ngân hàng':<35}{'số dư ban đầu':<20}{'số tiền nạp':<20}{'Số tiền rút':<20}{'Phí giao dịch':<20}{'Số dư cuối kỳ':<20}{'Phân loại'}")
                print("-" * 100)
                print(f"{account.id:<10}"
                    f"{account.owner_name:<35}"
                    f"{account.bank_name:<35}"
                    f"{account.initial_balance:<20}"
                    f"{account.deposit_amount:<20}"
                    f"{account.withdraw_amount:<20}"
                    f"{account.transaction_fee:<20}"
                    f"{account.final_balance:<20}"
                    f"{account.balance_type}")
                found = True
            if name in account.bank_name.lower():
                print("-" * 300)
                print(f"{'Mã TK':<10}{'Tên chủ TK':<35}{'Tên ngân hàng':<35}{'số dư ban đầu':<20}{'số tiền nạp':<20}{'Số tiền rút':<20}{'Phí giao dịch':<20}{'Số dư cuối kỳ':<20}{'Phân loại'}")
                print("-" * 100)
                print(f"{account.id:<10}"
                    f"{account.owner_name:<35}"
                    f"{account.bank_name:<35}"
                    f"{account.initial_balance:<20}"
                    f"{account.deposit_amount:<20}"
                    f"{account.withdraw_amount:<20}"
                    f"{account.transaction_fee:<20}"
                    f"{account.final_balance:<20}"
                    f"{account.balance_type}")
                found = True
        if not found:
            print("Không tìm thấy tài khoản phù hợp!")
manager = BankAccountManager()
while True:
    print("""
                ============ MENU =============
                1. Hiển thị danh sách tài khoản
                2. Thêm tài khoản mới
                3. Cập nhật tài khoản
                4. Xóa tài khoản
                5. Tìm kiếm tài khoản
                6. Thoát chương trình
                ==========================================
""")

    choice = input("Chọn chức năng (1-6): ").strip()
    if choice == "1":
        manager.show_all()
    elif choice == "2":
        manager.add_account()
    elif choice == "3":
        manager.update_account()
    elif choice == "4":
        manager.delete_account()
    elif choice == "5":
        manager.search_account()
    elif choice == "6":
        print("Cảm ơn đã sử dụng hệ thống quản lý tài khoản ngân hàng!")
        break
    else:
        print("Lựa chọn không hợp lệ! Vui lòng chọn lại")
    