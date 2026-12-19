import copy
import functools
l = {1, 2, 3, 4, 5}
l.remove(5)
print("The set after removing an element is:", l)

def calc(a: int, b: str) -> bool:
    return True

print(calc.__annotations__['b'])

x = "python"
print(x.capitalize())

x = {"a":1, "b":2, "c":3}
x.clear()
print("The dictionary after removing all elements is:", x)
# print("The dictionary after removing all elements is:", x)

a, *b, c = [1, 2, 3, 4, 5]
print(a)
print(b)
print(c)

x = "abie123ee"
print(x.isalnum())

for i in range(1, 11):
    pass
print(i)

g = (x for x in range(10))
print(list(g), list(g))

print(2**3 + 5 == 9 and 2*5 == 10)

a = {1, 2, 3}
b = {3, 4, 5}
print(a|b)
print(a&b)
print(a^b)

words = ["apple", "kiwi", "banana"]
words.sort(key=len)
print(words)

def calc(a: int, b: str) -> bool:
    return True
print(calc.__annotations__['b'])
print(calc.__annotations__['a'])

x = {"a":1}
y = {"b":2}
z = {**x, **y}
print(z)

a = 1
b = a
a = 2
print(b)

a = [[1,2], [3, 4]]
b = copy.deepcopy(a)
a = [[5, 6], [7, 8]]
print(b)

x = [1, 2, 3]
y = [4, 5, 6, 7]
x.extend([8,9])
print(x)

x.append(10)
x.remove(1)
print(x)

def func(x, y=[]):
    y.append(x)
    return y

print(func(1))
print(func(2))

x = "hello"
print(x.zfill(10))

x = {"a":1, "b":2, "c":3}
for i in x:
    print(i)

l = [1, 2, 3, 4, 5]
l.pop(0)
print(l)

dict1 = {"a":1, "b":2}
dict2 = {"b":3, "c":4}
result = dict1 | dict2
print(result)   
#有重复的key情况下, 右边的值会覆盖左边的值

x = [1, 2, 3, 4]
print(x[1:4])
x[1:3] = [9, 9, 9]
print(x)
x.insert(2, 10)
print(x)
x.append(11)
print(x)

a = [1, 2, 3]
print(any(a))
print(bool(1))
print(bool(1.5))
print(bool(0))

l = lambda x: x**2
print(l(5))

l = functools.reduce(lambda x, y: x + y, [1, 2, 3, 4])
print(l)
print(id(l))

frozen_set = frozenset([1, 2, 3, 4])
print(frozen_set)
#frozen_set.add(5)  # This will raise an AttributeError since frozensets are immutable

normal_set = {1, 2, 3, 4}
print(normal_set)
normal_set.add(5)
print(normal_set)
normal_set.remove(2)
print(normal_set)

def my_function(l_list):
    new_list = []
    for i in l_list:
        if len(new_list) > 5:
            new_list.append(i)
    return new_list.sort()

def read_file(file_path):
    new_list = []
    with open(file_path, "r") as f:
        new_list = f.read().split(" ")

str1 = "Hello, World, hi!"
str2 = str1.partition(",")
print(str2)

# while True:
#    print("Hello")

x = "apple"
print(x.find("z"))

map1 = map(lambda x: x**2, [1, 2, 3, 4])
print(type(map1))
print(list(map1))

with open("test.txt", "w") as f:
    f.write("Hello, World!")
    f.flush()  # Ensure the content is written to the file

x = {1, 2, 3, 4}
x.discard(5)
print(x)

set1 = {1, 2, 3}
set2 = {3, 4, 5}
print(set1 - set2)

x = 1
def my_func():
    global x # 在函数中改全局变量
    x = 2
    y = "test"

    def inner_func():
        #nonlocal x 
        #嵌套函数中使用nonlocal来修改外层函数中的变量变量
        x = 3
        nonlocal y
        y = "inner"
        print("The value1 of x is:", x)
        print("The value1 of y is:", y)
    print("The value2 of x is:", x)
    print("The value2 of y is:", y)
    inner_func() # 该函数定义之后,在函数中声明,才能够执行

#str = 4
print(str(5))

print("The value of x is:", x)
my_func()

x = [1, 2, 3]
y = x[:] # 相当于浅拷贝一个列表, x追加一个值后, y的输出不会改变
#y = x   
x.append(4)
print(y)

x = {1, 2, 3}
x.add(4)
print(x)

x = [1, 2, 3, 4]
y = x[:]
x.append(5)
print(y)
# 相当于浅拷贝,浅拷贝需要关注的是里面的嵌套元素

with open("test.txt", "wb") as f:
    f.write(b"Hello, World!")
    f.flush()  # Ensure the content is written to the file

with open("test.txt", "rb") as f:
    content = f.read()

print(content)  # Output: b'Hello, World!'
print(type(content))  # Output: <class 'bytes'>

dict1 = {"a":1, "b":2}
dict2 = {"b":2, "a":1}
if dict1 == dict2:
    print("The two dictionaries are equal.")
else:
    print("The two dictionaries are not equal.")

def add(a: int, b: int) -> int:
    return a + b

print(add.__annotations__)

x = [1, 2, 3, 1]
x.clear()
print(x)

x = [1, 2, 3, 4, 1]
print(x.index(1))  # 返回元素第一次出现的索引

print(bool(""))
print(bool("False"))

def handle_log(file):
    log_dict = {}
    error_count = 0
    info_count = 0
    warn_count = 0
    with open(file, "r") as f:
        for line in f:
            log_tag = line.strip().split()[2]
            if "ERROR" in log_tag:
                error_count += 1
            elif "INFO" in log_tag:
                info_count += 1
            elif "WARN" in log_tag:
                warn_count += 1
    log_dict["ERROR"] = error_count
    log_dict["INFO"] = info_count
    log_dict["WARN"] = warn_count
    return log_dict


def deduplicate_list(input_list):
    new_list = []
    for i in input_list:
        if i not in new_list:
            new_list.append(i)
    return new_list


def sum():
    num_str = input("Please enter an integer: ")
    if num_str == "":
        return 0.0
    else:
        total = float(num_str) + sum()
        print("The sum is:", total)
        return total

# 递归调用的三要素： 参数，终止条件，以及递归式。不能永远调用下去。
# 阶乘： factorial
def fact(n: int) -> int:
    if n == 0:
        return 1
    else:
        return n * fact(n - 1)

print(fact(9))  # 9! = 9 * 8 * 7 * 6 * 5 * 4 * 3 * 2 * 1 = 362880


# total = 0.0放入参数， 值会随着递归继续传递
# total = 0.0放入函数第一行，值会被每次调用重新初始化
def sum_num(total=0.0):
    num_str = input("Please input int or float numbers:")
    print("Total is:", total)
    while True:
        if num_str == "":
            return 0.0
        try:
            num_float = float(num_str)
        except (ValueError, UnboundLocalError) as e:
            print("Input error: ", e)
            return sum_num(total)
        
        total += num_float
        print("The current sum is: ", total)
        return sum_num(total)

#sum_num()

# 晚上重新写


"""
0
1
2.5
abc
4
输入空行时结束
输入不是整数或浮点数时忽略
每输入一个数字，就输出当前的和
使用递归函数
递归函数的要素： 终止条件，递归函数，参数
"""

# odd是基数, even是偶数
def is_odd_or_even(num):
    if num % 2 == 0:
        return "even"
    else:
        return "odd"

print(is_odd_or_even(5))

# 比较三个数的大小
def max_num(a, b, c):
    if not all(isinstance(x, int) for x in (a, b, c)):
        raise ValueError("All inputs must be integers.")
    tmp_max_num = a
    if tmp_max_num < b:
        tmp_max_num = b
    if tmp_max_num < c:
        tmp_max_num = c
    return tmp_max_num

# print(max_num(8.0, 2, 3))

# 从用户那里读数一个整数
# 计算从1到该整数的和
def sum_to_n():
    num = input("Please input an integer: ")
    if num == "":
        return 0
    try:
        num_int = int(num)
    except ValueError:
        print("Input error: please input an integer.")
        return sum_to_n()
    sum_num = num_int * (num_int + 1) // 2
    print("The sum from 1 to", num_int, "is:", sum_num)

x = dict.fromkeys(["a", "b", "c"], 0)
print(x)


def polygon_perimeter():
    """计算多边形的周长：用户逐点输入坐标，输入空行终止，自动闭合多边形计算周长"""
    import math

    points = []  # 存储所有点的 (x, y) 坐标

    point_index = 1
    while True:
        # 提醒用户输入第 n 个点的 x 坐标
        x_str = input(f"请输入第{point_index}个点的x坐标（输入空行终止）：")
        if x_str == "":
            break  # 输入为空，终止程序

        try:
            x = float(x_str)
        except ValueError:
            print("输入无效，请输入一个数字。")
            continue

        # 提醒用户输入第 n 个点的 y 坐标
        y_str = input(f"请输入第{point_index}个点的y坐标：")

        try:
            y = float(y_str)
        except ValueError:
            print("输入无效，请输入一个数字。")
            continue

        points.append((x, y))
        print(f"已记录点{point_index}：({x}, {y})")
        point_index += 1

    # 计算多边形周长
    n = len(points)
    if n < 2:
        print("点数不足，无法构成多边形。")
        return 0.0

    perimeter = 0.0

    # 相邻点之间的距离
    for i in range(n - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]
        dist = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
        perimeter += dist
        print(f"点{i+1}到点{i+2}的距离：{dist:.4f}")

    # 最后一个点到第一个点的距离（闭合多边形）
    x1, y1 = points[-1]
    x2, y2 = points[0]
    dist = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
    perimeter += dist
    print(f"点{n}到点1的距离（闭合）：{dist:.4f}")

    print(f"\n多边形总周长：{perimeter:.4f}")
    return perimeter


# 调用函数进行测试（可注释掉）
# polygon_perimeter()

# 冒泡排序
# [5, 4, 3, 2, 1, 0] -> [0, 1, 2, 3, 4, 5]
def bubble_sort(test_list):
    len_list = len(test_list)
    for i in test_list:
        for j in range(0, len_list-1):
            tmp_value = test_list[j]
            if tmp_value > test_list[j+1]:
                tmp_value = test_list[j]
                test_list[j] = test_list[j+1]
                test_list[j+1] = tmp_value
    return test_list

test_l = [7, 9, 2, 3, 5, 0]
print(bubble_sort(test_l))