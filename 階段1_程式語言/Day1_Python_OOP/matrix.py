# 題目三：實作矩陣
#
# 實作一個 Matrix 類別：
#
# a = Matrix([[1, 2], [3, 4]])
# b = Matrix([[5, 6], [7, 8]])
#
# print(a)
# # [1, 2]
# # [3, 4]
#
# print(a + b)
# # [6, 8]
# # [10, 12]
#
# print(a * 2)
# # [2, 4]
# # [6, 8]
#
# print(a[0])      # [1, 2]（第一行）
# print(a[1][1])   # 4（第二行第二個元素）
# print(len(a))    # 2（幾行）
#
# 進階：讓矩陣可以用 with 語句，離開時印出 "Matrix released"
# with Matrix([[1, 2], [3, 4]]) as m:
#     print(m[0])  # [1, 2]
# # Matrix released

class Matrix:
    def __init__(self, data):
        self.data = data  # 你來填

    def __str__(self):
        rows = []
        for row in self.data:
            rows.append(str(row))
        return "\n".join(rows)

    def __add__(self, other):
        result = []
        for i in range(len(self.data)):
            row =[]
            for j in range(len(self.data[i])):
                row.append(self.data[i][j] + other.data[i][j])
            result.append(row)
        return Matrix(result)
            

    def __mul__(self, factor):
        result = []
        for i in range(len(self.data)):
            row = []
            for j in range(len(self.data[i])):
                row.append(self.data[i][j]*factor)
            result.append(row)
        return Matrix(result)
          # 你來填

    def __getitem__(self, index):
        return self.data[index]

    def __len__(self):
        return len(self.data)  # 你來填

    def __enter__(self):
        return self  # 你來填

    def __exit__(self, exc_type, exc_val, exc_tb):
        print(f"Matrix released")
        return False  # 你來填

# 測試
if __name__ == "__main__":
    a = Matrix([[1, 2], [3, 4]])
    b = Matrix([[5, 6], [7, 8]])

    print(a)
    # 預期：
    # [1, 2]
    # [3, 4]

    print(a + b)
    # 預期：
    # [6, 8]
    # [10, 12]

    print(a * 2)
    # 預期：
    # [2, 4]
    # [6, 8]

    print(a[0])      # 預期：[1, 2]
    print(a[1][1])   # 預期：4
    print(len(a))    # 預期：2

    with Matrix([[1, 2], [3, 4]]) as m:
        print(m[0])  # 預期：[1, 2]
    # 預期印出：Matrix released
