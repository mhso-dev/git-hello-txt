def divide(a, b):
    if b == 0:
        return None
    return a / b


print(divide(10, 2))
result = divide(10, 0)
if result is None:
    print("0으로 나눌 수 없습니다.")
else:
    print(result)
