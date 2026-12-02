
student_id = input("請輸入完整學號：").strip().upper()

tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

daily_spend = [
    100 + 10 * a,
    150 + 10 * b,
    0,
    200 + 10 * c,
    50 + 10 * s
]

n = 3 + c % 3

def cumulative_spend(daily_spend, n):
    if n == 0:
        return 0

    return cumulative_spend(
        daily_spend, n - 1
    ) + daily_spend[n - 1]

print("學號：", student_id)
print("每日費用：", daily_spend)
print("指定n：", n)

total = cumulative_spend(daily_spend, n)

print(f"指定前{n}天累計：{total}元")

for i in range(6):
    result = cumulative_spend(daily_spend, i)
    print(f"前{i}天：{result}元")

print("空資料：", cumulative_spend([], 0), "元")
