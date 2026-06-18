from abc import ABC, abstractmethod

class BaseAccount(ABC):
    bank_name = "Vietcombank"
    def __init__(self, account_number, account_name, balance=0):
        self.account_number = account_number
        self._account_name = ""
        self.name_account = account_name
        self._BaseAccount__balance = balance

    @abstractmethod
    def deposit(self, amount):
        pass

    @abstractmethod
    def withdraw(self, amount):
        pass

    @property
    def balance(self):
        return self.__balance

    def _set_balance(self, amount):
        self.__balance = amount

    @property
    def name_account(self):
        return self._account_name

    @name_account.setter
    def name_account(self, name):
        self._account_name = name.strip().upper()

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_bank_name(cls, new_name):
        cls.bank_name = new_name

    def __add__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance + other.balance
    
    def __lt__(self, other):
        if not isinstance(other, BaseAccount):
            return NotImplemented
        return self.balance < other.balance
    
class SavingsAccount(BaseAccount):
    def __init__(self, account_number, account_name, balance, interest_rate):

        super().__init__(account_number, account_name, balance)

        self.interest_rate = interest_rate

    def deposit(self, amount):
        if amount <= 0:
            return False
        self._set_balance(self.balance + amount)
        return True

    def withdraw(self, amount):
        fee = amount * 0.02
        total = amount + fee

        if total > self.balance:
            print("Không đủ số dư")
            return False

        self._set_balance(self.balance - total)
        print(f"Phí phạt: {fee:,.0f}")
        return True
    
    def apply_interest(self):
        interest = self.balance * self.interest_rate
        self._set_balance(self.balance + interest)

        print(f"Lãi nhận được: {interest:,.0f} VND")


class CreditAccount(BaseAccount):
    def __init__(self,account_number,account_name,balance,credit_limit):
        super().__init__(account_number, account_name, balance)
        self.credit_limit = credit_limit

    def deposit(self, amount):
        self._set_balance(self.balance + amount)
        return True
    
    def withdraw(self, amount):
        new_balance = self.balance - amount
        if new_balance < -self.credit_limit:
            print("Vượt quá hạn mức thấu chi cho phép")
            return False
        self._set_balance(new_balance)
        return True
    
class DigitalPremiumMixin:
    def cashback_reward(self, amount):

        if amount > 5_000_000:
            cashback = amount * 0.01
            self._set_balance(self.balance + cashback)
            print(f"Hoàn tiền {cashback:,.0f} VND")


class HybridAccount(SavingsAccount, DigitalPremiumMixin):
    pass

class VNPayGateway:
    def execute_pay(self,account,amount):
        account.withdraw(amount)

        print(f"[VNPay] Thanh toán {amount:,.0f} VND")

class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        account.withdraw(amount)
        print(f"[Viettel Money] Thanh toán {amount:,.0f} VND")

def process_payment(payment_gateway, account,amount):
    try:
        payment_gateway.execute_pay(account,amount)
        print("Thanh toán thành công!")
    except AttributeError:
        print("Cổng thanh toán không hợp lệ hoặc chưa được tích hợp")

def open_new_account():
    global current_account

    try:
        choice_account = int(input("""--- CHỌN LOẠI TÀI KHOẢN ---
1. Savings Account (Tài khoản Tiết kiệm)
2. Credit Account (Tài khoản Tín dụng)
3. Hybrid Account (Tài khoản Đa năng)
Chọn loại tài khoản (1-3): """))

        if choice_account == 1:
            enter_number_account = input("Nhap so tai khoan: ")

            if not BaseAccount.validate_account_number(enter_number_account):
                print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
                return

            enter_name_account_owner = input("Nhap ten chu tai khoan: ")

            enter_interest_rate = float(input("Nhap lai suat nam: "))

            account = SavingsAccount(
                enter_number_account,
                enter_name_account_owner,
                10000000,
                enter_interest_rate
            )

            accounts.append(account)
            current_account = account

            print("Mo tai khoan tiet kiem thanh cong")
            print(f"Chu tai khoan: {account.name_account}")
            
        elif choice_account == 2:
            enter_number_account = input("Nhap so tai khoan: ")

            if not BaseAccount.validate_account_number(enter_number_account):
                print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
                return

            enter_name_account_owner = input("Nhap ten chu tai khoan: ")

            enter_credit_limit = float(input("Nhap han muc tin dung: "))

            account = CreditAccount(
                enter_number_account,
                enter_name_account_owner,
                0,
                enter_credit_limit
            )

            accounts.append(account)
            current_account = account

            print("Mo tai khoan tin dung thanh cong")
            print(f"Chu tai khoan: {account.name_account}")

        elif choice_account == 3:
            enter_number_account = input("Nhap so tai khoan: ")

            if not BaseAccount.validate_account_number(enter_number_account):
                print("Số tài khoản không hợp lệ! Phải gồm đúng 10 chữ số.")
                return

            enter_name_account_owner = input("Nhap ten chu tai khoan: ")

            enter_interest_rate = float(input("Nhap lai suat nam: "))

            account = HybridAccount(
                enter_number_account,
                enter_name_account_owner,
                10000000,
                enter_interest_rate
            )
            accounts.append(account)
            current_account = account
            print("Mo tai khoan da nang thanh cong")
            print(f"Chu tai khoan: {account.name_account}")

    except ValueError:
        print("Du lieu khong hop le")

def show_account_information():
    global current_account

    if current_account is None:
        print("Hệ thống chưa có thông tin tài khoản.")
        return

    print("\n--- THÔNG TIN TÀI KHOẢN ---")
    print(f"Loai tai khoan: {type(current_account).__name__}")
    print(f"Ngan hang: {current_account.bank_name}")
    print(f"So tai khoan: {current_account.account_number}")
    print(f"Chu tai khoan: {current_account.name_account}")
    print(f"So du: {current_account.balance:,.0f}")

    if isinstance(current_account, SavingsAccount):

        print(f"Lai suat: {current_account.interest_rate * 100}%")

    print("\nMRO:")

    for cls in current_account.__class__.mro():
        print(cls.__name__)

def transaction_menu():
    global current_account

    if current_account is None:
        print("Chua co tai khoan")
        return

    try:
        choice = int(input("""
1. Nap tien
2. Rut tien
Chon: """))
        amount = float(input("Nhap so tien: "))

        if choice == 1:
            current_account.deposit(amount)
            print("Nap tien thanh cong")

            if isinstance(current_account, HybridAccount):
                current_account.cashback_reward(amount)

        elif choice == 2:
            current_account.withdraw(amount)
        print(f"So du hien tai: {current_account.balance:,.0f}")

    except ValueError:
        print("Du lieu khong hop le")

def apply_interest_menu():
    global current_account

    if current_account is None:
        print("Chua co tai khoan")
        return

    if isinstance(current_account, (SavingsAccount, HybridAccount)):
        current_account.apply_interest()
        print(f"So du moi: {current_account.balance:,.0f}")

    else:
        print("Tai khoan nay khong ho tro tinh lai")
        
def compare_account():
    global current_account

    if len(accounts) < 2:
        print("Can it nhat 2 tai khoan")
        return
    
    print("\nDanh sach tai khoan:")
    other_accounts = []

    for acc in accounts:
        if acc != current_account:
            other_accounts.append(acc)

    for index, acc in enumerate(other_accounts):
        print(index, acc.name_account)

    choose = int(input("Chon: "))
    account_b = other_accounts[choose]

    try:
        choose = int(input("Chon tai khoan: "))
        account_b = accounts[choose]
        print("\nSo sanh")
        if current_account < account_b:
            print("Tai khoan hien tai nho hon")
        else:
            print("Tai khoan hien tai lon hon hoac bang")
        total_money = current_account + account_b
        print(f"Tong tien: {total_money:,.0f}")
    except:
        print("Lua chon khong hop le")

class VNPayGateway:
    def execute_pay(self, account, amount):
        account.withdraw(amount)
        print(f"VNPay da thanh toan {amount:,.0f}")

def process_payment(payment_gateway, account, amount):
    try:
        payment_gateway.execute_pay(account, amount)
    except AttributeError:
        print("Cong thanh toan khong hop le")

class ViettelMoneyGateway:
    def execute_pay(self, account, amount):
        account.withdraw(amount)
        print(f"Viettel Money da thanh toan {amount:,.0f}")

def payment_menu():
    global current_account
    if current_account is None:
        print("Chua co tai khoan")
        return
    try:
        choice = int(input("""
1. VNPay
2. Viettel Money
Chon cong thanh toan: """))
        amount = float(
            input("Nhap so tien hoa don: "))
        if choice == 1:
            gateway = VNPayGateway()
        elif choice == 2:
            gateway = ViettelMoneyGateway()
        else:
            print("Lua chon sai")
            return
        process_payment(gateway, current_account, amount)
    except ValueError:
        print("Du lieu khong hop le")

accounts = []
current_account = None
def main():
    while True:
        try:
            choice = int(input("""\n\n===== VIETCOMBANK DIGIBANK PRO SIMULATOR =====
1. Mở tài khoản mới (Chọn loại tài khoản)
2. Xem thông tin & Kiểm tra thứ tự kế thừa (MRO)
3. Giao dịch Nạp / Rút tiền & Tính điểm thưởng (Đa hình)
4. Tích lũy / Áp dụng lãi suất định kỳ
5. Kiểm tra tính năng gộp tài khoản & So sánh (Overloading)
6. Thanh toán hóa đơn qua Cổng trung gian (Duck Typing)
7. Thoát chương trình
==============================================
Chọn chức năng (1-7): """))
            
            match choice:
                case 1:
                    open_new_account()
                case 2:
                    show_account_information()
                case 3:
                    transaction_menu()
                case 4:
                    apply_interest_menu()
                case 5:
                    compare_account()
                case 6:
                    payment_menu()
                case 7:
                    print("Cảm ơn đã trải nghiệm hệ thống Vietcombank Digibank Pro Simulator!")
                    break
        except ValueError:
            print("loi khong hop le")

if __name__ == "__main__":
    main()