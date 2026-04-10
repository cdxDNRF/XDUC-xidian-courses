def count_chars(s):
    daxie = sum(1 for c in s if c.isupper())
    xiaoxie = sum(1 for c in s if c.islower())
    sz = sum(1 for c in s if c.isdigit())
    others = len(s) - daxie - xiaoxie - sz

    return (daxie, xiaoxie, sz, others)

test_string = "Hello, World! 123"
result = count_chars(test_string)
print(f"大写字母: {result[0]}, 小写字母: {result[1]}, 数字: {result[2]}, 其他字符: {result[3]}")