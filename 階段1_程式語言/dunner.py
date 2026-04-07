# 題目一：實作撲克牌
#
# 實作一個 Card 類別代表撲克牌，需支援以下行為：
#
# c1 = Card("A", "Spades")
# c2 = Card("K", "Hearts")
# c3 = Card("A", "Spades")
#
# print(c1)          # A of Spades
# print(repr(c1))    # Card('A', 'Spades')
# print(c1 == c3)    # True
# print(c1 == c2)    # False
#
# cards = {c1, c3}
# print(len(cards))  # 1（c1 和 c3 相同，set 去重）

class Card:
    RANK = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
    SUITS = ["Clubs", "Diamonds", "Hearts", "Spades"]

    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return self.rank + " of " + self.suit

    def __repr__(self):
        # Q: 為什麼用 f-string？
        # A: f-string 讓你把變數塞進字串，不是只能用 f-string，
        #    也可以用 + 串接或 .format()，但 f-string 最簡潔。
        # Q: 為什麼 rank 和 suit 外面要加 \' ？
        # A: 輸出結果裡有單引號 Card('A', 'Spades')，
        #    f-string 用 " 包住，內部的單引號直接寫 ' 即可。
        return f"Card('{self.rank}', '{self.suit}')"

    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit

    def __hash__(self):
        # Q: hash 是什麼？
        # A: 把任意值轉成固定整數的函式，讓 set/dict 可以快速比較物件。
        #    相同輸入永遠回傳相同數字，不可逆，查找速度 O(1)。
        # Q: 為什麼用 tuple？
        # A: hash() 只接受不可變型別，tuple 是最簡單的不可變容器。
        #    用 list 會報錯，直接串接字串可能造成碰撞。
        # Q: {c1, c3} 是 dict 嗎？
        # A: 不是，是 set。dict 是 {"key": "value"}。
        #    set 和 dict 都靠 hash 運作，放進兩者都會呼叫 __hash__。
        return hash((self.rank, self.suit))

# 測試
if __name__ == "__main__":
    c1 = Card("A", "Spades")
    c2 = Card("K", "Hearts")
    c3 = Card("A", "Spades")

    print(c1)           # 預期：A of Spades
    print(repr(c1))
    print(c1 == c3)    # True
    print(c1 == c2)    # False

    cards = {c1, c3}
    print(len(cards))  # 1（c1 和 c3 相同，set 去重）