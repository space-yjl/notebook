# 系统随机出1 - 100
# 的数字作为底数，让用户输入一个数字，
# 如果用户输入的数字比底数小，则提示用户输入的数字小，
# 如果用户输入的数字比底数大，则提示用户输入的数字大，
# 如果用户输入的数字等于底数，则提示用户输入的数字正确，游戏结束。
import random

rand = random.randint(1, 100)
print("底数是：", rand)
while True:
    num = int(input("请输入数字："))
    if num > rand:
        print("数字太大")
    elif num < rand:
        print("数字太小")
    else:
        print("恭喜你，猜对了")
        break