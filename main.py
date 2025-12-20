from decimal import Decimal  # 导入Decimal类，用于高精度数值计算
from ini import *  # 导入ini.py中的所有函数和类
import time

# 实例化运算类，用于调用各类运算方法及统计操作次数
op = Operations()

# 主循环：持续接收用户操作，直到用户选择退出
while True:
    # 显示菜单并获取用户选择
    choice_welcome = welcome()
    # 校验用户选择的有效性（转换为1-9的整数）
    choice_welcome = check_input_choice(choice_welcome,1,9)
    
    # 处理用户选择：查看历史记录
    if choice_welcome == 8:
        choice_history = history_submenu()  # 调用历史记录二级菜单的函数
        choice_history = check_input_choice(choice_history,1,2)
        if choice_history == 1:
            read_history()
        elif choice_history == 2:
            clear_history()
        input("按回车键退出")  # 暂停等待用户确认
    
    # 处理用户选择：退出程序
    elif choice_welcome == 9:
        print("本次操作次数：", op.Op_times, "次")  # 打印本次使用的总操作次数
        print("感谢使用，再见！")
        time.sleep(1)
        break  # 退出主循环，结束程序
    
    # 处理用户选择：各类运算（1-7）
    else:
        # 获取并校验第一个运算数（转换为Decimal类型以保证精度）
        a = Decimal(str(check_input_int(input("请输入一个数字："))))
        # 获取并校验第二个运算数
        b = Decimal(str(check_input_int(input("请输入一个数字："))))
        
        # 根据选择调用对应的运算方法
        if choice_welcome == 1:
            op.add(a, b)
            input("按回车键退出")
        elif choice_welcome == 2:
            op.subtract(a, b)
            input("按回车键退出")
        elif choice_welcome == 3:
            op.multiply(a, b)
            input("按回车键退出")
        elif choice_welcome == 4:
            op.divide(a, b)
            input("按回车键退出")
        elif choice_welcome == 5:
            op.modulus(a, b)
            input("按回车键退出")
        elif choice_welcome == 6:
            op.floor_divide(a, b)
            input("按回车键退出")
        elif choice_welcome == 7:
            op.power(a, b)
            input("按回车键退出")