# Abstract Class 練習題
#
# 題目一：付款系統
#
# 建立以下結構：
# Payment（抽象基底類別）
#   - CreditCard（信用卡）
#   - Cash（現金）
#   - LinePay（Line Pay）
#
# 每種付款方式都必須實作：
#   - pay(amount) -> str   # 執行付款，回傳付款訊息
#   - refund(amount) -> str  # 退款，回傳退款訊息
#
# 需支援以下行為：
#
# c = CreditCard("1234-5678")
# ca = Cash()
# l = LinePay("user@line.com")
#
# print(c.pay(500))      # 信用卡 1234-5678 付款 500 元
# print(c.refund(500))   # 信用卡 1234-5678 退款 500 元
# print(ca.pay(300))     # 現金付款 300 元
# print(ca.refund(300))  # 現金退款 300 元
# print(l.pay(200))      # Line Pay user@line.com 付款 200 元
# print(l.refund(200))   # Line Pay user@line.com 退款 200 元
#
# ---
#
# 題目二：直接實例化抽象類別會怎樣？
# 試著執行以下程式，把錯誤訊息寫在註解裡：
#
# p = Payment()
# 錯誤訊息：

from abc import ABC, abstractmethod

class Payment(ABC):
    def __init__(self, method):
        self.method = method

    @abstractmethod
    def get_method(self):
        pass

    def pay(self, numbers):
        return f"{self.get_method()}付款 {numbers} 元"

    def refund(self, numbers):
        return f"{self.get_method()}退款 {numbers} 元"

class CreditCard(Payment):
    # Q: 程式怎麼分辨卡號和 email？
    # A: 程式不分辨，兩者都只是字串存進 self.method。
    #    區分的是類別，不是內容。
    #    CreditCard 的 get_method() 前綴固定是「信用卡」，
    #    LinePay 的 get_method() 前綴固定是「Line Pay」。
    def get_method(self):
        return f"信用卡 {self.method} "

class Cash(Payment):
    # Q: Cash 為什麼要覆寫 __init__？
    # A: Payment.__init__ 要求傳入 method 參數，
    #    但 Cash() 不傳任何東西，所以覆寫 __init__ 讓它不需要參數。
    def __init__(self):
        pass
    def get_method(self):
        return f"現金"

class LinePay(Payment):
    def __init__(self, useremail):
        # Q: super().__init__ 需要傳 self 嗎？
        # A: 不需要，super() 已經知道是哪個物件，自動處理。
        super().__init__(useremail)

    def get_method(self):
        # Q: self.method() 和 self.method 差在哪？
        # A: method 是屬性（字串），不是方法，不能加括號呼叫。
        #    加括號會報錯：'str' object is not callable
        return f"Line Pay {self.method} "

# Q: 為什麼用 Abstract Class 而不是普通繼承？
# A: 這就是多型（Polymorphism）：同樣呼叫 pay()，
#    根據建立的類別不同，get_method() 各自回傳不同結果。
#    Abstract Class 強制每個子類別都必須實作 get_method()，
#    忘記實作的話建立物件時直接報錯，而不是執行時才出問題。

if __name__ == "__main__":
    c = CreditCard("1234-5678")
    ca = Cash()
    l = LinePay("user@line.com")

    print(c.pay(500))
    print(c.refund(500))
    print(ca.pay(300))
    print(ca.refund(300))
    print(l.pay(200))
    print(l.refund(200))
