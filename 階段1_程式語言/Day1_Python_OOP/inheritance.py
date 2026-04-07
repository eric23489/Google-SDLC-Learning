# 繼承與 MRO 練習題
#
# 題目一：動物叫聲
#
# 建立以下繼承結構：
# Animal（基底類別）
#   - Dog（狗）
#   - Cat（貓）
#   - GuideDog（導盲犬，繼承自 Dog）
#
# 需支援以下行為：
#
# d = Dog("Rex")
# c = Cat("Whiskers")
# g = GuideDog("Buddy")
#
# print(d.describe())   # 我是 Rex，我說：Woof
# print(c.describe())   # 我是 Whiskers，我說：Meow
# print(g.describe())   # 我是 Buddy，我說：Woof (guide)
#
# print(isinstance(g, Dog))     # True
# print(isinstance(g, Animal))  # True
class Animal:
    def __init__(self,name):
        self.name = name
    # Q: 為什麼每個方法都要加 self？
    # A: Python 呼叫方法時會自動把物件本身傳進去，self 用來接住它。
    #    不加 self 會報錯：takes 0 positional arguments but 1 was given
    def speak(self):
        return "..."
    def describe(self):
        # Q: self.speak 和 self.speak() 差在哪？
        # A: self.speak 是方法本身（函式物件），self.speak() 才是呼叫它取得回傳值
        return f"我是{self.name}，我說:{self.speak()}"

class Dog(Animal):
    def speak(self):
        return "Woof"
class Cat(Animal):
    def speak(self):
        return "Meow"
class GuideDog(Dog):
    # Q: 為什麼 GuideDog 繼承 Dog 而不是 Animal？
    # A: 繼承用 is-a 關係判斷。GuideDog is a Dog（導盲犬是一種狗），
    #    繼承 Dog 才能重用 Dog 的行為，isinstance(g, Dog) 也才會是 True。
    # Q: 不用 super() 也可以嗎？
    # A: 可以，直接寫 return "Woof (guide)" 也能過測試。
    #    但用 super() 的好處是：Dog.speak() 改了，GuideDog 會自動跟著更新。
    def speak(self):
        return super().speak() + "(guide)"

#if __name__ == "__main__":
#    d = Dog("Rex")
#    c = Cat("Whiskers")
#    g = GuideDog("Buddy")

#    print(d.describe())   # 我是 Rex，我說：Woof
#    print(c.describe())   # 我是 Whiskers，我說：Meow
#    print(g.describe())   # 我是 Buddy，我說：Woof (guide)

#    print(isinstance(g, Dog))     # True
#    print(isinstance(g, Animal))  # True
# ---
#
# 題目二：員工薪資系統
#
# 建立以下繼承結構：
# Employee（基底類別）
#   - FullTimeEmployee（全職員工，月薪固定）
#   - PartTimeEmployee（兼職員工，時薪 x 工時）
#
# emp1 = FullTimeEmployee("Alice", 50000)
# emp2 = PartTimeEmployee("Bob", 200, 80)  # 時薪200，工時80小時
#
# print(emp1.get_salary())  # 50000
# print(emp2.get_salary())  # 16000
# print(emp1.describe())    # Alice 的月薪為 50000
# print(emp2.describe())    # Bob 的月薪為 16000
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def get_salary(self):
        return self.salary
    def describe(self):
        return f"{self.name}的月薪為{self.salary}"

class FullTimeEmployee(Employee):
    # Q: FullTimeEmployee 為什麼只有 pass？
    # A: 全職員工直接繼承 Employee 的所有方法，不需要覆寫任何東西。
    pass

class PartTimeEmployee(Employee):
    def __init__(self, name, hourly_rate, hours):
        # Q: 為什麼要呼叫 super().__init__？
        # A: 讓父類別設定 self.name 和 self.salary，
        #    不呼叫的話 self.name 不存在，describe() 會報錯。
        # Q: super().__init__ 裡不需要傳 self？
        # A: 不需要，super() 已經知道是哪個物件，自動處理。
        super().__init__(name, hourly_rate)
        self.hours = hours
    def get_salary(self):
        # Q: 屬性和方法可以同名嗎（例如 self.salary 和 def salary）？
        # A: 不行，同名會互相覆蓋導致報錯。所以方法改名為 get_salary()。
        return self.salary * self.hours
    def describe(self):
        return f"{self.name}的月薪為{self.get_salary()}"

if __name__ == "__main__":
    emp1 = FullTimeEmployee("Alice", 50000)
    emp2 = PartTimeEmployee("Bob", 200, 80)  # 時薪200，工時80小時

    print(emp1.get_salary())  # 50000
    print(emp2.get_salary())  # 16000
    print(emp1.describe())    # Alice 的月薪為 50000
    print(emp2.describe())    # Bob 的月薪為 16000
# ---
#
# 題目三：MRO 推理（不需要寫程式，直接寫答案在註解裡）
#
# class A:
#     def who(self): return "A"
#
# class B(A):
#     def who(self): return "B"
#
# class C(A):
#     pass
#
# class D(B, C):
#     pass
#
# class E(C, B):
#     pass
#
# 問：
# 1. D().who() 回傳什麼？
# 2. E().who() 回傳什麼？
# 3. D.__mro__ 的順序是？
# 4. E.__mro__ 的順序是？
#
# 答：
# 1. B（不是 A）
#    MRO 是 D → B → C → A，Python 從左找，B 有 who() 就停了，不會到 A
# 2. B
#    MRO 是 E → C → B，C 沒有 who()，繼續找到 B，回傳 B
# 3. D → B → C → A → object
#    漏掉了結尾的 A → object
# 4. E → C → B → A → object
#    漏掉了結尾的 A → object
#
# Q: class D(B, C) 只是指定繼承的路徑嗎？
# A: 對，括號裡指定繼承來源，Python 根據這個決定 MRO 順序。
#    規則：1. 自己優先  2. 括號由左到右  3. 最後一定是 object
#    括號順序很重要：class D(B, C) 和 class D(C, B) 的 MRO 不同。
#
# Q: object 是什麼？
# A: Python 所有類別的根基底類別，所有類別都自動繼承它。
#    提供預設的 __str__、__repr__ 等方法。
#    寫 dunder 方法時其實是覆寫 object 的預設行為。

