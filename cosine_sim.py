def cosine(a, b):
    if len(a) != len(b):
        raise ValueError("请输入长度相同的列表")
    if all(x == 0 for x in a) or all(y == 0 for y in b):
        raise ValueError("输入的列表不能全为零")
    sum_sqr_a = 0
    sum_sqr_b = 0
    dot_product = 0
    for x, y in zip(a, b):
        dot_product += x * y
        sum_sqr_a += x * x
        sum_sqr_b += y * y
    result = dot_product / ((sum_sqr_a**0.5) * (sum_sqr_b**0.5))
    return result


if __name__ == "__main__":
    try:
        a = list(map(float, input("请输入列表1（用空格隔开）：").split()))
        b = list(map(float, input("请输入列表2（用空格隔开）：").split()))
        print(cosine(a, b))
    except ValueError as e:
        print(f"计算错误:{e}")
