import random

secret_number = random.randint(1, 1000)
max_attempts = 7
attempts = 0

print("我已经想好了一个 1 到 100 之间的数字，你有 7 次机会！")

while attempts < max_attempts:
    guess = int(input("请输入你的猜测："))
    attempts += 1

    if guess < secret_number:
        print("太小了～")
    elif guess > secret_number:
        print("太大了～")
    else:
        print(f"🎉 恭喜你，第 {attempts} 次就猜对了！")
        break
else:
    # while 循环“正常结束”（没有被 break）时会执行
    print(f"😢 很遗憾，7 次机会用完了，正确答案是 {secret_number}")
