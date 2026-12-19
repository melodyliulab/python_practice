import string
import json
import os
from collections import Counter
"""
统计单词出现次数
忽略大小写
忽略标点符号
count_words("a b. A") -> {a: 2, b:1}
"""
def count_words(test_str):
    # 去除标点符号
    new_str = ''.join([i for i in test_str if i not in string.punctuation])
    result_dict = dict()
    test_list = new_str.split(" ")
    # [a, b., A]
    for i in test_list:
        # 忽略大小写
        i = i.lower()
        if i not in result_dict.keys():
            result_dict[i] = 1
        else:
            result_dict[i] += 1
    return result_dict

test_string = "a A? b"
print(count_words(test_string))

# 去重并保持原来的顺序
# [3, 1, 3, 2, 1] -> [3, 1, 2]
def dedupe(test_l) -> list: 
    dedupe_list = list()
    for i in test_l:
        if i not in dedupe_list:
            dedupe_list.append(i)
    return dedupe_list

test_list = [3, 1, 3, 2, 1]
print(dedupe(test_list))

# 异位词排序
# ["eat","tea","tan","ate","nat","bat"] -> [["eat","tea","ate"],["tan","nat"],["bat"]]
def group_anagrams(test_l) -> list[list]:
    new_list = [[]]
# 不行， 这道题比较难， 我暂时写不出来

"""
平均数
average([1, 2, 3, 4]) == 2.5
average([10]) == 10
average([]) == 0
"""
def average_nums(test_list) -> float:
    len_test_list = len(test_list)
    if len_test_list == 0:
        return 0
    else:
        sum_list = sum(test_list)
        av_num = sum_list / len_test_list
        return av_num

print(average_nums([1, 2, 3, 4]))
print(average_nums([10]))
print(average_nums([0]))

"""
找出列表中出现次数最多的元素，及其个数
[1, 1, 1, 2, 2, 0] -> 最多的元素1， 出现次数3
[1] -> 最多的元素1， 出现次数0
[] -> 列表为空
"""
def find_max_element(test_list) -> None:
    element_dict = dict()
    if test_list == []:
        print("Null list, try another one!")
    else:
        for i in test_list:
            if i not in element_dict.keys():
                element_dict[i] = 1
            else:
                element_dict[i] += 1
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
def bubble_sort(test_list) -> list:
    len_test_list = len(test_list)
    for i in test_list:
        for j in range(0, len_test_list - 1):
            if test_list[j] > test_list[j + 1]:
                test_list[j], test_list[j + 1] = test_list[j + 1], test_list[j] 
    print(("The sorted list is: {}").format(test_list))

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
def easy_path_practice():
    # 立方列表
    test_list = list(range(1, 11))
    print([i**3 for i in test_list])
    # 按长度从长到短排序
    test_str_list = ["bb", "a", "ccc"]
    sorted_test_str_list = sorted(test_str_list, key=len, reverse=True)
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

easy_path_practice()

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


    