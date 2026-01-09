"""
Pythonリスト操作のサンプルコード
"""

# === リストの作成 ===
print("=== リストの作成 ===")
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]
empty_list = []

print(f"fruits: {fruits}")
print(f"numbers: {numbers}")
print(f"mixed: {mixed}")
print(f"empty_list: {empty_list}")

# === 要素へのアクセス ===
print("\n=== 要素へのアクセス ===")
print(f"fruits[0]: {fruits[0]}")  # 最初の要素
print(f"fruits[-1]: {fruits[-1]}")  # 最後の要素
print(f"fruits[1:3]: {fruits[1:3]}")  # スライス

# === 要素の追加 ===
print("\n=== 要素の追加 ===")
fruits.append("orange")  # 末尾に追加
print(f"append('orange')後: {fruits}")

fruits.insert(1, "grape")  # 指定位置に挿入
print(f"insert(1, 'grape')後: {fruits}")

fruits.extend(["mango", "kiwi"])  # 複数要素を追加
print(f"extend(['mango', 'kiwi'])後: {fruits}")

# === 要素の削除 ===
print("\n=== 要素の削除 ===")
fruits.remove("grape")  # 値を指定して削除
print(f"remove('grape')後: {fruits}")

removed = fruits.pop()  # 末尾の要素を取り出し
print(f"pop()後: {fruits}, 取り出した値: {removed}")

removed = fruits.pop(0)  # インデックス指定で取り出し
print(f"pop(0)後: {fruits}, 取り出した値: {removed}")

del fruits[0]  # インデックス指定で削除
print(f"del fruits[0]後: {fruits}")

# === リストの検索 ===
print("\n=== リストの検索 ===")
numbers = [1, 2, 3, 2, 4, 2, 5]
print(f"numbers: {numbers}")
print(f"2のインデックス: {numbers.index(2)}")  # 最初の出現位置
print(f"2の出現回数: {numbers.count(2)}")  # 出現回数
print(f"3 in numbers: {3 in numbers}")  # 存在確認
print(f"10 in numbers: {10 in numbers}")

# === リストのソート ===
print("\n=== リストのソート ===")
unsorted = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"元のリスト: {unsorted}")

sorted_list = sorted(unsorted)  # 新しいリストを返す
print(f"sorted(): {sorted_list}")
print(f"元のリスト(変更なし): {unsorted}")

unsorted.sort()  # 元のリストを変更
print(f"sort()後: {unsorted}")

unsorted.reverse()  # 逆順にする
print(f"reverse()後: {unsorted}")

# 降順ソート
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
numbers.sort(reverse=True)
print(f"sort(reverse=True): {numbers}")

# === スライス操作 ===
print("\n=== スライス操作 ===")
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g']
print(f"letters: {letters}")
print(f"letters[2:5]: {letters[2:5]}")  # インデックス2から4まで
print(f"letters[:3]: {letters[:3]}")  # 最初から3つ
print(f"letters[3:]: {letters[3:]}")  # インデックス3から最後まで
print(f"letters[::2]: {letters[::2]}")  # 2つおきに取得
print(f"letters[::-1]: {letters[::-1]}")  # 逆順

# === リスト内包表記 ===
print("\n=== リスト内包表記 ===")
# 基本形
squares = [x**2 for x in range(1, 6)]
print(f"squares: {squares}")

# 条件付き
evens = [x for x in range(10) if x % 2 == 0]
print(f"evens: {evens}")

# 変換
words = ["hello", "world", "python"]
upper_words = [word.upper() for word in words]
print(f"upper_words: {upper_words}")

# === 便利な関数 ===
print("\n=== 便利な関数 ===")
nums = [10, 20, 30, 40, 50]
print(f"nums: {nums}")
print(f"len(nums): {len(nums)}")  # 長さ
print(f"min(nums): {min(nums)}")  # 最小値
print(f"max(nums): {max(nums)}")  # 最大値
print(f"sum(nums): {sum(nums)}")  # 合計

# === リストのコピー ===
print("\n=== リストのコピー ===")
original = [1, 2, 3]
shallow_copy = original.copy()  # 浅いコピー
slice_copy = original[:]  # スライスによるコピー

original.append(4)
print(f"original: {original}")
print(f"shallow_copy: {shallow_copy}")
print(f"slice_copy: {slice_copy}")

# === リストの結合 ===
print("\n=== リストの結合 ===")
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2
print(f"list1 + list2: {combined}")

repeated = list1 * 3
print(f"list1 * 3: {repeated}")

# === enumerate と zip ===
print("\n=== enumerate と zip ===")
colors = ["red", "green", "blue"]
for i, color in enumerate(colors):
    print(f"  インデックス {i}: {color}")

names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
print("zipの例:")
for name, age in zip(names, ages):
    print(f"  {name}は{age}歳")
