import string
import json
import os
from collections import Counter
import re
"""
统计单词出现次数
忽略大小写
忽略标点符号
count_words("a b. A") -> {a: 2, b:1}
"""
def count_words(text):
    # 去除标点符号
    clean_text = ''.join([i for i in text if i not in string.punctuation])
    word_counts = dict()
    test_list = clean_text.split(" ")
    # [a, b., A]
    for i in test_list:
        # 忽略大小写
        i = i.lower()
        if i not in word_counts.keys():
            word_counts[i] = 1
        else:
            word_counts[i] += 1
    return word_counts

test_string = "a A? b"
print(count_words(test_string))

# 去重并保持原来的顺序
# [3, 1, 3, 2, 1] -> [3, 1, 2]
def dedupe(items) -> list: 
    unique_items = list()
    for i in items:
        if i not in unique_items:
            unique_items.append(i)
    return unique_items

test_list = [3, 1, 3, 2, 1]
print(dedupe(test_list))

"""
平均数
average([1, 2, 3, 4]) == 2.5
average([10]) == 10
average([]) == 0
"""
def average(test_list) -> float:
    if not test_list:
        return 0
    else:
        sum_list = sum(test_list)
        av_num = sum_list / len(test_list)
        return av_num

print(average([1, 2, 3, 4]))
print(average([10]))
print(average([0]))

"""
找出列表中出现次数最多的元素，及其个数
[1, 1, 1, 2, 2, 0] -> 最多的元素1， 出现次数3
[1] -> 最多的元素1， 出现次数0
[] -> 列表为空
"""
def find_max_element(items) -> None:
    element_dict = dict()
    if items == []:
        print("Null list, try another one!")
    else:
        for i in items:
            element_dict[i] = element_dict.get(i, 0) + 1
        max_value = max(element_dict.values())
        for k, v in element_dict.items():
            if v == max_value:
                print(("The max element is {}, it appears {} times").format(k, v))

find_max_element([1, 1, 1, 2, 2, 0])
find_max_element([1])
find_max_element([])

"""
bubble sort:
[5, 4, 3, 1, 2] -> [1, 2, 3, 4, 5]
"""
# 冒泡排序：每一个元素跟它下面的元素比较， 小的值冒上来
def bubble_sort(items) -> list:
    item_count = len(items)
    for i in items:
        for j in range(0, item_count - 1):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j] 
    print(("The sorted list is: {}").format(items))

bubble_sort([5, 4, 3, 1, 2])

"""
# 找出全部，不重叠匹配。 返回匹配结果组成的列表
print(re.findall(r"[a-z]+", test_string))
# 扫描，匹配到第一个即结束。匹配成功返回match对象
print(re.search(r"[a-z]+", test_string))
# re.sub 替换，匹配到内容即执行替换
print(re.sub(r"[^\w]", "", test_string))
"""
"""
定义字符串 s = "python is fun"，打印它的长度、首字母大写的版本（s.title()）、反转后的结果。
把 "a,b,c" 切成列表，再用 - 连回去。
用 f-string 输出 x=3, y=4, 和是7（x 和 y 是变量）。
"""

def str_practice():
    s = "python is fun"
    print("The length of the string is: {}".format(len(s)))
    print("Title version: {}".format(s.title()))
    l = "a,b,c"
    print("List version: {}".format(l.split(",")))
    print("Join version: {}".format("-".join(l.split(","))))
    x = 3
    y = 4
    print(f"x={x}, y={y}, sum={x+y}")

str_practice()

"""
创建列表 [5, 3, 8, 1]，依次完成：末尾加 10、删除 3、排序、打印最大值。
用 enumerate 打印每个元素及其下标。
一行代码交换两个变量的值
"""
def list_practice():
    l = [5, 3, 8, 1]
    l.append(10)
    l.remove(3)
    l.sort()
    print(f"The modified list is: {l}")
    print(f"The max value of the list is: {max(l)}")
    for i, v in enumerate(l):
        print(i, v)
    x = 9
    y = 10
    print(f"Before -- x: {x}, y: {y}")
    x, y = y, x
    print(f"After -- x: {x}, y: {y}")

list_practice()

"""
统计列表 ["a", "b", "a", "c", "a"] 中每个元素的出现次数，存入字典。
遍历字典，打印 键: 值。
求两个列表 [1,2,3] 和 [2,3,4] 的交集和差集。
"""
def dict_set_practice():
    l = ["a", "b", "a", "c", "a"]
    d = dict()
    for ch in l:
        d[ch] = d.get(ch, 0) + 1
    print(f"The dict is: {d}")
    for k, v in d.items():
        print(f"str: {k}, appear times: {v}")
    s1 = [1,2,3]
    s2 = [2,3,4]
    print(f"s1 & s2: {set(s1) & set(s2)}, while s1 - s2: {set(s1) - set(s2)}")

dict_set_practice()

"""
打印 1 到 20 中所有能被 3 整除的数。
写一个 while 循环，累加 1 到 100，输出结果。
判断一个数是奇数还是偶数，用 if / else 打印。
"""
def loop_practice():
    print("1 到 20 中所有能被 3 整除的数: ")
    l = []
    print([i for i in range(1, 21) if i % 3 == 0])
    i = sum = 0
    while i <= 100:
        sum = sum + i
        i = i + 1
    print(f"The sum from 1 to 100 is: {sum}")

    def is_odd_or_even(num):
            if num % 2 == 0:
                print(f"{num} is even")
            else:
                print(f"{num} is odd")
    test_num = 6
    is_odd_or_even(test_num)

loop_practice()

"""
写 is_even(n)，返回 True 或 False。
写 average(nums)，空列表返回 0。
写函数 describe(name, age=18)，返回字符串 "Tom, 18"。
"""
def func_practice():
    def is_even(n):
        if n % 2 == 0:
            return True
        else:
            return False

    def average(nums):
        if nums == []:
            return 0
        else:
            return sum(nums) / len(nums)

    def describe(name, age=18):
        return f"{name}, {age}"

    print(is_even(10))
    print(is_even(9))
    print(average([7, 8, 9, 10, 11, 18]))
    print(describe("Tom"))

func_practice()

"""
用推导式生成 1 到 10 的立方列表。
对 ["bb", "a", "ccc"] 按长度从长到短排序。
把 [("a", 2), ("b", 1)] 按第二个元素从小到大排序。
"""
def sorting_practice():
    # 立方列表
    test_list = list(range(1, 11))
    print([i**3 for i in test_list])
    # 按长度从长到短排序
    str_list = ["bb", "a", "ccc"]
    sorted_test_str_list = sorted(str_list, key=len, reverse=True)
    print(f"Sort by str len: {sorted_test_str_list}")
    # 把 [("a", 2), ("b", 1)] 按第二个元素从小到大排序
    test_tuple_list = [("a", 2), ("b", 1)]
    second_item = sorted([i[1] for i in test_tuple_list])
    new_list = []
    for i in second_item:
        for j in test_tuple_list:
            if i == j[1]:
                new_list.append(j)
    print(f"The sorted list is: {new_list}")

sorting_practice()

def file_practice():
    with open("test.txt", "w") as f:
        f.write("hello\nworld\n")

    with open("test.txt", "r") as f:
        for line in f:
            print(line.strip())

    # 写json文件
    with open("data.json", "w") as f:
        json.dump([{"a": 1}, [1, 2, 3], "hello", 42], f)

    # 读json文件
    with open("data.json", "r") as f:
        print(json.load(f))

    try:
        x = int("abc")
    except ValueError as e:
        print(f"出错: {e}")
    finally:
        print("结束")

    print(os.path.exists("test.txt"))
    counts = Counter("aab")
    print(counts["a"])
    print(counts["b"])
    # 出现最多的一项
    print(counts.most_common(1))

file_practice()

"""
把列表 ["a", "b", "c"] 每个元素一行写入 out.txt，再读出来并打印行数。
写 safe_div(a, b)，除数为 0 时返回 None（用 try/except）。
把字典 {"x": 1} 写成 JSON 文件，再读回来。
"""
def complex_file_practice():
    with open("out.txt", "w") as f:
        for i in ["a", "b", "c"]:
            f.write(f"{i}\n")

    with open("out.txt", "r") as f:
        text_list = f.readlines()
        print(f"Lines of text is: {len(text_list)}")

    def safe_div(a, b):
        try:
            result = a / b
        except ZeroDivisionError as e:
            print(f"Error: {e}")
            result = None
        finally:
            print(f"Result is: {result}")

    safe_div(3, 0)
    safe_div(18, 2)

    with open("data.json", "w") as f:
        json.dump({"x": 1}, f)
    with open("data.json", "r") as f:
        print(json.load(f))
    
complex_file_practice()       

# 栈的实现, 后进先出
class Stack:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        if not self.items:
            raise IndexError("Empty")
        return self.items.pop()

    def __length__(self):
        return len(self.items)

s = Stack()
s.push(1)
s.push(2)
s.pop()
# 如果s是Stack的实例, 就会调用Stack类中定义的__len__
print(f"s: {s}, the length of s: {s.__length__()}")

"""
写一个 Counter2 类：__init__ 里初始化 self.n = 0，方法 add() 让 n 加 1，方法 get() 返回 n。
"""
class Counter2:
    def __init__(self):
        self.n = 0

    def add(self):
        self.n = self.n + 1

    def get(self):
        return self.n

s = Counter2()
s.add()
s.add()
print(f"Get the current number: {s.get()}")

"""
写一个函数 top_words(text, k)：
把文本按空格切分、统一小写、统计次数，
返回出现次数最多的 k 个单词（用字典计数加 sorted，不用 Counter）
"""
def top_words(text, k):
    text_list = text.lower().split(" ")
    count_dict = dict()
    for ch in text_list:
        if ch not in count_dict.keys():
            count_dict[ch] = 1
        else:
            count_dict[ch] = count_dict[ch] + 1
    print(f"count_dict: {count_dict}")

    # 排序
    # 按照value的大小, 进行降序排列
    sorted_count_dict_values = sorted(count_dict.values(), reverse=True)
    print(f"Sorted values: {sorted_count_dict_values}")
    for i in sorted_count_dict_values[0:k]:
        for x, y in count_dict.items():
            if y == i:
                print(f"{x, y}")

def top_words_easy_way(text, k):
    count_dict = dict()
    for i in text.lower().split(" "):
        count_dict[i] = count_dict.get(i, 0) + 1

    if k <= 0:
        return []

    # sorted中的key需要是一个函数, 可以是内置函数,自定义函数或者是lambda表达式
    # 要能接受一个元素并返回用于排序的值
    sorted_dict = sorted(count_dict.items(), key=lambda item: item[1], reverse=True)
    print(f"Sorted dict: {sorted_dict}")
    expect_result = sorted_dict[0:k]
    for i in expect_result:
        print(f"The expected result: word - {i[0]}, appear times - {i[1]}")

text = "abc hello world abc ef cd world world"
test_time = 2
top_words_easy_way(text, test_time)
# 出现最多的一个单词是 world 3
# 出现最多的两个单词是 world 3, abc 2

# 异位词排序
# ["eat","tea","tan","ate","nat","bat"] -> [["eat","tea","ate"],["tan","nat"],["bat"]]
def group_anagrams(test_l) -> list[list]:
    new_list = []
    while test_l:
        n_list = []
        compare_item = test_l[0]
        n_list.append(compare_item)
        test_l.remove(compare_item)
        for i in test_l:
            if sorted(i) == sorted(compare_item):
                n_list.append(i)
                test_l.remove(i)
                print(f"New list is: {n_list}")
        new_list.append(n_list)
    sorted_new_list = sorted(new_list, key=len, reverse=True)
    print(f"The anagrams list is: {new_list}")
    print(f"The sorted anagrams list is: {sorted_new_list}")

#test_items = ["eat","tea","tan","ate","nat","bat"]
test_items = ["tba","eat","tea","tan","ate","nat","bat"]
group_anagrams(test_items)

# 异位词分组的另一种方法：key为排序后的关键字，value为各项异位词
def another_way_group_anagrams(items):
    d = {}
    for i in items:
        key = "".join(sorted(i))
        if key not in d:
            d[key] = []
        d[key].append(i)
    print(f"New dict is: {d}")
    result = list(d.values())
    print(f"Result is: {result}")

test_items = ["tba","eat","tea","tan","ate","nat","bat"]
another_way_group_anagrams(test_items)

# [5,3,4,1,2] -> [1, 2, 3, 4, 5]
def sort_bubble(items):
    for i in items:
        for j in range(len(items)-1):
            if items[j] > items[j+1]:
                items[j], items[j+1] = items[j+1], items[j]
    print(f"Sorted items: {items}")

test_items = [5,3,4,1,2,9]
sort_bubble(test_items)

"""
在整数列表 nums 中找出两个不同位置的数，使它们的和等于 target，
返回这两个数的下标（列表，如 [0, 1]）。题目保证恰好有一组答案，同一个位置的数不能用两次。
nums = [2, 7, 11, 15]，target = 9。因为 2 + 7 = 9，它们的下标是 0 和 1，返回 [0, 1]。
"""
def two_nums(nums, target):
    for i in nums:
        pair_num = target - i
        if pair_num in nums:
            print(f"The two num are: {nums.index(i)}, {nums.index(pair_num)}")
            break

test_nums = [2, 7, 11, 15]
test_target = 17
two_nums(test_nums, test_target)

"""
字符串 s 只包含 ()[]{} 六种字符。判断括号是否有效：
"""
def is_valid(s):
    valid_items = ["(", ")", "[", "]", "{", "}"]
    valid_tuple = [("(", ")"), ("[", "]"), ("{", "}")]
    list_s = list(s)
    print(f"{list_s}")
    for i in list_s:
        # 包含六种字符以外的字符
        if i not in valid_items:
            return False

    for i in list_s:
        for j in valid_tuple:
            if i in j:
                if (j[0] in s and j[1] not in s) or (j[1] in s and j[0] not in s):
                    # 只有一个符号出现, 另一个配对符号不出现的情况
                    print("Situation 1: Only one appears.")
                    return False
            # ([)] 出现的顺序不对
                if list_s.index(j[0]) % 2 == list_s.index(j[1]) % 2:
                    print("Situation 2: Appear order is not corrct.")
                    return False
    return True

s1 = "([])?"
print(f"Whether the string is true: {is_valid(s1)}")
s2 = "([]"
print(f"Whether the string is true: {is_valid(s2)}")
s3 = "([])"
print(f"Whether the string is true: {is_valid(s3)}")

"""
反转字符串
"abc" -> "cba"
["a", "b", "c"] -> ["c", "b", "a"]
"""
def reverse_str(s):
    new_list = list()
    count = 0
    list_s = list(s)
    while count < len(s):
        new_list.append(list_s.pop())
        count = count + 1
    return "".join(new_list)
"""
def reverse_str(s):
    return s[::-1]
"""
test_str = "abcde"
print(f"The orginal str is: {test_str}, the revered str is: {reverse_str(test_str)}")

"""
aba - True
abc - False
只看字母和数字
忽略大小写
"""
def is_palindrome(s):
    new_str = "".join(re.findall(r'\w', s)).lower()
    reversed_str = "".join(list(new_str)[::-1])
    if reversed_str == s:
        return True
    return False

test_str = "cabac"
print(f"Str {test_str} is palindrome: {is_palindrome(test_str)}")

"""
top_k_frequent(nums, k)
要求：返回列表 nums 中出现次数最多的前 k 个元素（列表，顺序不限）。假设答案唯一。
[1, 1, 1, 2, 2] -> 出现最多的1个元素是1, 出现3次; 出现最多的2个元素是1 => 3次, 2 => 2次
"""
def top_k_frequent(nums, k):
    count_dict = dict()
    for i  in nums:
        count_dict[i] = count_dict.get(i, 0) + 1
    sorted_list = sorted(count_dict.items(), key=lambda item: item[1], reverse=True)
    result_list = sorted_list[0:k]
    print(f"The most appeared {k} elements are:")
    for i in result_list:
        print(f"{i[0]} => {i[1]} times")

test_nums = [1, 1, 1, 2, 2]
test_k = 2
top_k_frequent(test_nums, test_k)

"""
在所有 ERROR 日志里，找出重复出现次数最多的前 3 种错误信息。
"""
def log_stat(text):
    with open("test.log", "w") as f:
        f.write(text)

    with open("test.log", "r") as f:
        info_list = f.readlines()
    # print(info_list)

    # 查找所有有ERROR的行
    error_list = list()
    for i in info_list:
        if i.split(" ")[2] == "ERROR":
            error_list.append(i.strip("\n"))
    # print(f"ERROR lines: {error_list}")

    count_type = dict()
    for i in error_list:
        error_info = i.split("ERROR ")[1]
        count_type[error_info] = count_type.get(error_info, 0) + 1
    # print(count_type)

    sorted_count_type = sorted(count_type.items(), key=lambda item: item[1], reverse=True)
    # print(sorted_count_type)

    print(f"The top 3 error info are: {sorted_count_type[0:3]}")


test_text = """2026-12-18 10:00:01 INFO  service started
2026-12-18 10:00:02 ERROR db timeout
2026-12-18 10:00:03 ERROR disk full
2026-12-18 10:00:04 ERROR db timeout
2026-12-18 10:00:05 INFO  request ok
2026-12-18 10:00:06 ERROR db timeout
2026-12-18 10:00:07 ERROR disk full
2026-12-18 10:00:08 ERROR auth failed
2026-12-18 10:00:09 WARN  slow query
"""
log_stat(test_text)
    

