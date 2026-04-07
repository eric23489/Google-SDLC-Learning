# Day 2 - 進階資料結構
# 主題：collections、heapq、itertools

from collections import defaultdict, Counter, deque
import heapq
import itertools


# ── defaultdict ──────────────────────────────────────────────
# 存取不存在的 key 時自動初始化，不會 KeyError
word_list = ["apple", "banana", "apple", "cherry", "banana", "apple"]

freq = defaultdict(int)
for word in word_list:
    freq[word] += 1
print("defaultdict:", dict(freq))
# {'apple': 3, 'banana': 2, 'cherry': 1}

graph = defaultdict(list)
graph["A"].append("B")
graph["A"].append("C")
graph["B"].append("D")
print("graph defaultdict:", dict(graph))


# ── Counter ──────────────────────────────────────────────────
# 計數專用，支援加減與 most_common()
counter = Counter(word_list)
print("\nCounter:", counter)
print("most common 2:", counter.most_common(2))

c1 = Counter("aabbc")
c2 = Counter("abc")
print("Counter 相減:", c1 - c2)   # Counter({'a': 1, 'b': 1})


# ── deque ────────────────────────────────────────────────────
# 雙端佇列，O(1) appendleft / popleft（list 的 insert(0) 是 O(n)）
dq = deque([1, 2, 3])
dq.appendleft(0)
dq.append(4)
print("\ndeque:", dq)
dq.popleft()
dq.pop()
print("deque after pop:", dq)

# 固定大小的 sliding window
window = deque(maxlen=3)
for i in range(6):
    window.append(i)
    print(f"  window after append {i}:", list(window))


# ── heapq ────────────────────────────────────────────────────
# Python 只有 min-heap；max-heap 用負數模擬
nums = [3, 1, 4, 1, 5, 9, 2, 6]
heap = nums[:]
heapq.heapify(heap)
print("\nmin-heap:", heap)
print("heappop:", heapq.heappop(heap))

# nlargest / nsmallest
print("3 largest:", heapq.nlargest(3, nums))
print("3 smallest:", heapq.nsmallest(3, nums))

# max-heap 技巧（存負數）
max_heap = [-n for n in nums]
heapq.heapify(max_heap)
print("max-heap top:", -heapq.heappop(max_heap))


# ── itertools ────────────────────────────────────────────────
print("\n--- itertools ---")

# chain：串接多個 iterable
combined = list(itertools.chain([1, 2], [3, 4], [5]))
print("chain:", combined)

# product：笛卡兒積（多層 for loop 的替代）
pairs = list(itertools.product("AB", [1, 2]))
print("product:", pairs)

# combinations / permutations
print("combinations(3,2):", list(itertools.combinations([1, 2, 3], 2)))
print("permutations(3,2):", list(itertools.permutations([1, 2, 3], 2)))

# groupby：需先排序
data = [("fruit", "apple"), ("veggie", "carrot"), ("fruit", "banana"), ("veggie", "broccoli")]
data.sort(key=lambda x: x[0])
for key, group in itertools.groupby(data, key=lambda x: x[0]):
    print(f"groupby '{key}':", [item[1] for item in group])

# islice：惰性切片（不展開整個 iterable）
print("islice:", list(itertools.islice(range(100), 5, 10)))
