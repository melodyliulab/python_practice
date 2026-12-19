import re 
import unittest
import datetime as dt

def score_grade():
    '''
    题目：成绩等级判断
    编写一个Python程序，要求用户输入一个整数成绩（0-100），然后根据以下规则输出对应的等级：
        • 90分及以上：A
        • 80分到89分：B
        • 70分到79分：C
        • 60分到69分：D
        • 60分以下：E
    注意：如果输入的成绩不在0-100范围内，输出 "无效成绩"
    '''
    score = int(input('请输入成绩（0-100）：'))
    if score < 0 or score > 100:
        print('无效成绩') 
    elif score >= 90:
        print('你的成绩等级是： A')
    elif score >= 80:
        print('你的成绩等级是： B')
    elif score >= 70:
        print('你的成绩等级是： C')
    elif score >= 60:
        print('你的成绩等级是： D')
    else:
        print('你的成绩等级是： E')

def func(a, b=[]):
    b.append(a)
    return b

# print(func(1))
# print(func(2, []))
# print(func(3))

# funcs = [lambda x: x + i for i in range(3)]
# print([f(10) for f in funcs]) 

funcs = [lambda x: x + i for i in range(3)]
#print([f(10) for f in funcs])  # 输出 [12, 12, 12]，因为闭包捕获了变量 i 的引用，最终 i 的值为 2

def counter():
    count = 0
    def inner():
        nonlocal count
        count += 1
        return count
    return inner

c1 = counter()
c2 = counter()
print(c1())  # 输出 1
print(c1())  # 输出 2
print(c2())  # 输出 1
# 知识点考察：考察闭包，嵌套函数等，内层要修改外层闭包变量count,必须加nonlocal声明，否则会被判定为局部变量报错

result = [ i for i in range(5) if i % 2 == 0 ]
print(result)  # 输出 [0, 2, 4]

# 考察可变对象的引用，原对象会不会边
a = [1, 2, 3]
w = a
a.append(4)
print(w)  # 输出 [1, 2, 3, 4]，因为 w 是 a 的引用，a 的修改会影响 w

w.append(5)
print(a)  # 输出 [1, 2, 3, 4, 5]，因为 w 是 a 的引用，w 的修改会影响 a


# 知识点：考察函数是普通对象，可以赋值，可以传递给别的函数
def sum(a,  b):
    return a + b

test = sum  # 将函数 sum 赋值给变量 test
print(test(2, 3))  # 输出 5，调用 test 实际上是调用 sum 函数

# 知识点： 简单装饰器

def decorator(func):
    def wrapper(*args, **kwargs):
        print("Before calling the function.")
        result = func(*args, **kwargs)
        print("After calling the function.")
        return result
    return wrapper

@decorator
def test_sum(a, b):
    return a + b

# print(test_sum(5, 7))  # 输出 Before calling the function. After calling the function. 12

def test_list_square(test_list):
    return [x**2 for x in test_list if x%2 == 0]

def count_words(text):
    words = text.split()
    # 统计每个单词出现的次数
    word_count = {}
    for word in words:
        word_count[word] = word_count.get(word, 0) + 1
    return word_count

# test_text = "hello world hello python"
# word_count_result = count_words(test_text)
# print(word_count_result)  # 输出 {'hello': 2, 'world': 1, 'python': 1}

pattern = r"hello" # r表示原始字符串，用于避免转义字符的干扰，一般在做正则表达的时候使用
text = "hello world, hello python"

match = re.match(pattern, text)  # 从字符串的起始位置匹配正则表达式
if match: # match对象属于真值，if判断为成立，进入分值
    print("匹配成功", match.group())  # 输出 匹配成功 hello
else: # match对象为None时，属于假值，if 判断不成立，走 else
    print("匹配失败") 


# 需要写一个json数据，来存储学生的姓名，科目和成绩
data = [
    {
        "name": "amy",
        "class": "english",
        "score": 95
    },
    {
        "name": "terry",
        "class": "math",
        "score": 100
    },
    {
        "name": "lila",
        "class": "art",
        "score": 100
    }
]

with open('file.txt', 'r') as f:
    #data = f.readlines()
    #data = f.read()
    data = f.readline()
    print(data)
    print(type(data))  # 输出 <class 'str'>，因为 read() 方法返回的是字符串

# 练习try, except
def get_integer_input():
    while True:
        try:
            data = int(input("请输入一个整数："))
            return data
        except ValueError:
            print("您输入的不是数字，请再次尝试输入！")

# get_integer_input()

def is_palindrome(s):
    s = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
    s_after = s[::-1]
    print(s, s_after)
    return s == s_after

class TestPalindrome(unittest.TestCase):
    def test_palindrome(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(is_palindrome("hello world"))
        self.assertTrue(is_palindrome(""))
        self.assertTrue(is_palindrome("race&&*car"))

class Solution:
    def twoSum(self, nums, target):
        """
        给定一个整数数组 nums 和一个目标值 target，请你在该数组中找出和为目标值的那两个整数，并返回他们的数组下标。
        你可以假设每种输入只会对应一个答案。但是，数组中同一个元素不能使用两遍。
        你可以按任意顺序返回答案。
        """
        # 思路：n
        new_dict = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in new_dict: # 判断的是键值
                return [new_dict[complement], i]
            new_dict[num] = i # 将余数的值作为建，将索引作为值存入字典中
        return []



        """
        num_map = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_map:
                return [num_map[complement], i]
            num_map[num] = i
            
        return []
        """

def if_leap_year(year):
    # 判断某年是否是闰年，闰年的二月有29天，普通的二月有28天
    # 规则：能被4整除，且不能被100整除；或者是能够被400整除
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0) :
        return True
    else:
        return False 


def days_of_one_month(year, month):
    # 计算某年的某个月有多少天
    list_31_days_month = [1,3,5,7,8,10,12]
    list_30_days_month = [4,6,9,11]
    if month in list_31_days_month:
        days = 31
    elif month in list_30_days_month:
        days = 30
    elif month == 2:
        if if_leap_year(year):
            days = 29
        else:
            days = 28
    return days

def the_third_wednesday(date):
    # eg: input: 07/2026
    while True:
        try:
            month_str, year_str = date.split("/")
            month, year = int(month_str), int(year_str)
            if not (1 <= month <=12 ):
                print("Please input again. The month should be between 1 and 12. ")
                date = input("Please input a date eg - 07/2026: ")
                continue
            if not (1 <= year <= 9999 ):
                print("Please input again. The year should be between 1 and 9999. ")
                date = input("Please input a date eg - 07/2026: ")
                continue
            break
        except (ValueError, IndexError):
            print("The input format is not correct. please input the correct format: eg - 07/2026")
            date = input("Please input a date eg - 07/2026: ")
    
    date_obj = dt.date(year, month, 1)
    first_day = date_obj.weekday()
    
    weekday_map = {0:"Monday", 1:"Tuesday", 2:"Wednesday", 3:"Thursday", 4:"Friday", 5:"Saturday", 6:"Sunday"}

    # 一个从第一天是周几，推断该月的第三个周三是哪天的字典
    # key为：该月的第一天是周几
    # value为：该月的第三个周三是哪天
    # 例如1：2， 该月的一号为周二，那么该月的第一个周三就为这个月的二号
    dict_first_day_first_wednesday = {2:1, 0:3, 1:2, 3:7, 4:6, 5:5, 6:4}

    if first_day in dict_first_day_first_wednesday.keys():
        the_first_wednesday = dict_first_day_first_wednesday[first_day]

    the_third_wednesday = the_first_wednesday + 14 
    str_the_third_wednesday = str(the_third_wednesday) + "/" + str(month) + "/" + str(year)
    
    print("The first day of this month {} is: {}".format(month, weekday_map[first_day]))
    print("The third wednesday of this month {} is: {}".format(month, str_the_third_wednesday))

if __name__ == '__main__':
    #unittest.main()
    """
    test = Solution()
    result = test.twoSum([2, 7, 11, 15], 9)
    print(result)  # 输出 [0, 1]，因为 nums[0] + nums[1] = 2 + 7 = 9
    """
    test_date = input("Please input a date eg - 07/2026: ")
    the_third_wednesday(test_date)