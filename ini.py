import datetime
import os

# 获取当前本地时间并格式化为「年-月-日 时:分:秒」
current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def welcome():
    """显示计算器欢迎界面及功能菜单，获取用户操作选择"""
    print("==============欢迎使用计算器V1.6==============")
    print("1.加法")
    print("2.减法")
    print("3.乘法")
    print("4.除法")
    print("5.取余")
    print("6.取整")
    print("7.幂运算")
    print("8.历史记录选项")
    print("9.退出")
    choice = input("请选择：")
    return choice


def history_submenu():
    print("1.查看历史记录")
    print("2.删除所有历史记录")
    choice = input("请选择：")
    return choice


def check_input_int(input_str):
    """
    检查输入是否为有效数字（整数或浮点数）
    若输入无效，循环提示用户重新输入，直到输入有效数字并返回
    """
    running = True
    while running:
        try:
            input_str = float(input_str)  # 转换为浮点数，支持整数和小数输入
            running = False
            return input_str
        except ValueError:
            input_str = input("输入错误，请重新输入：")


def check_input_choice(input_str, min_input, max_input):
    """
    检查用户选择是否为传入参数之间的有效整数
    若输入无效（非整数或超出范围），循环提示重新输入，直到有效并返回
    """
    running = True
    while running:
        try:
            input_str = int(input_str)
            if min_input <= input_str <= max_input:
                running = False
                return input_str
            else:
                input_str = input(f"选择错误，请输入{min_input}-{max_input}之间的数字：")
        except ValueError:
            input_str = input("输入错误，请重新输入数字：")


class Operations:
    """计算器运算类，包含各类运算方法及操作次数统计"""

    def __init__(self):
        self.Op_times = 0  # 记录总操作次数

    # 加法
    def add(self, num1, num2):
        """执行加法运算，打印结果并记录到历史文件，操作次数+1"""
        self.Op_times += 1
        print(f"{num1} + {num2} = {num1 + num2}")
        # 打开文件并追加写入运算记录
        write_history(f"[{current_time}] {num1} + {num2} = {num1 + num2}\n")

    # 减法
    def subtract(self, num1, num2):
        """执行减法运算，打印结果并记录到历史文件，操作次数+1"""
        self.Op_times += 1
        print(f"{num1} - {num2} = {num1 - num2}")
        write_history(f"[{current_time}] {num1} - {num2} = {num1 - num2}\n")

    # 乘法
    def multiply(self, num1, num2):
        """执行乘法运算，打印结果并记录到历史文件，操作次数+1"""
        self.Op_times += 1
        print(f"{num1} * {num2} = {num1 * num2}")
        write_history(f"[{current_time}] {num1} * {num2} = {num1 * num2}\n")

    # 除法
    def divide(self, num1, num2):
        """
        执行除法运算，若除数为0则提示错误，否则打印结果并记录到历史文件，操作次数+1
        """
        if num2 != 0:
            self.Op_times += 1
            print(f"{num1} / {num2} = {num1 / num2}")
            write_history(f"[{current_time}] {num1} / {num2} = {num1 / num2}\n")
        else:
            print("错误：除数不能为零！")

    # 取余
    def modulus(self, num1, num2):
        """
        执行取余运算，若除数为0则捕获异常并提示错误，否则打印结果并记录到历史文件，操作次数+1
        """
        try:
            self.Op_times += 1
            print(f"{num1} % {num2} = {num1 % num2}")
            write_history(f"[{current_time}] {num1} % {num2} = {num1 % num2}\n")
        except ZeroDivisionError:
            print("错误：除数不能为零！")

    # 取整
    def floor_divide(self, num1, num2):
        """
        执行取整除法运算，若除数为0则捕获异常并提示错误，否则打印结果并记录到历史文件，操作次数+1
        """
        try:
            self.Op_times += 1
            print(f"{num1} // {num2} = {num1 // num2}")
            write_history(f"[{current_time}] {num1} // {num2} = {num1 // num2}\n")
        except ZeroDivisionError:
            print("错误：除数不能为零！")

    # 幂运算
    def power(self, num1, num2):
        """
        执行幂运算（num1的num2次方），若为0的0次幂则提示无意义，否则打印结果并记录到历史文件，操作次数+1
        """
        if num1 == 0 and num2 == 0:
            print("错误：0的0次幂无意义！")
        else:
            self.Op_times += 1
            print(f"{num1} ^ {num2} = {num1 ** num2}")
            write_history(f"[{current_time}] {num1} ^ {num2} = {num1 ** num2}\n")


def write_history(op):
    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(op)


def read_history():
    """读取并打印历史运算记录，若文件不存在则提示无记录"""
    try:
        with open("history.txt", "r", encoding="utf-8") as f:
            user_history = f.read()
            if user_history != "":
                print(user_history)
            else:
                print("没有历史记录哦，快去做计算吧~")
    except FileNotFoundError:
        print("没有历史记录哦，快去做计算吧~")


def clear_history():
    file_path = "history.txt"
    user_bool_input = input("确认删除所有历史记录吗？，删除后不可恢复(y/n)")
    if user_bool_input != "y" and user_bool_input != "Y":
        return 0
    else:
        try:
            # 删除文件
            os.remove(file_path)
            print(f"成功删除文件：{file_path}")
        except FileNotFoundError:
            print(f"错误：文件 {file_path} 不存在")
        except PermissionError:
            print(f"错误：无权限删除 {file_path}（需管理员/root权限）")
        except Exception as e:
            print(f"删除失败：{str(e)}")
