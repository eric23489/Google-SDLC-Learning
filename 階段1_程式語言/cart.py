# 題目二：實作購物車
#
# 實作一個 Cart 類別，行為如下：
#
# cart = Cart()
# cart.add("apple", 30)
# cart.add("banana", 15)
# cart.add("orange", 25)
#
# print(len(cart))        # 3
# print("apple" in cart)  # True
# print("grape" in cart)  # False
#
# for item, price in cart:
#     print(f"{item}: {price}")
# # apple: 30
# # banana: 15
# # orange: 25
#
# total = cart["apple"] + cart["banana"]
# print(total)   # 45

class Cart:

    def __init__(self):
        self.item = {}  # 你來填
    def add(self, item, price):
        self.item[item] = price  # 你來填

    def __len__(self):
        return len(self.item)  # 你來填

    def __contains__(self, item):
        return item in self.item  # 你來填

    def __iter__(self):
        return iter(self.item.items())  # 你來填

    def __getitem__(self, item):
        return self.item[item]  # 你來填

# 測試
if __name__ == "__main__":
    cart = Cart()
    cart.add("apple", 30)
    cart.add("banana", 15)
    cart.add("orange", 25)

    print(len(cart))        # 預期：3
    print("apple" in cart)  # 預期：True
    print("grape" in cart)  # 預期：False

    for item, price in cart:
        print(f"{item}: {price}")
    # 預期：
    # apple: 30
    # banana: 15
    # orange: 25

    total = cart["apple"] + cart["banana"]
    print(total)            # 預期：45
