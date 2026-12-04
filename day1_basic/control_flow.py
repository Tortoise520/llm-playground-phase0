#=======if elif else========
k = 10
if k > 5:
    print("k is greater than 5")
elif k == 5:
    print("k is equal to 5")
else:
    print("k is less than 5")

# 三元表达式
label = '正' if k > 0 else '负'

#=======for loop========
for i in range(5):
    print(i)

for ch in 'hello':
    print(ch)

for k, v in {'a': 1, 'b': 2}.items():
    print(k, v)

for i, val in enumerate(['a', 'b', 'c']): # enumerate函数返回一个枚举对象，包含索引和值
    print(i, val)

# for ... else：循环正常结束（未被 `break`）时执行 `else`
for n in [2, 4, 6]:
    if n % 2 == 1:
        break
else:
    print("全是偶数")     # 会打印

#======while loop========
k = 5
while k > 0:
    print(k)
    k -= 1

# 同时支持while ... else：循环正常结束（未被 `break`）时执行 `else`


# 推导式
squares = [x*x for x in range(10) if x % 2 == 0]     # 列表推导
gen = (x*x for x in range(10))                       # 生成器表达式
d = {k: v for k, v in zip("ab", [1, 2])}             # 字典推导
s = {x for x in range(5)}                            # 集合推导
print(squares)
print(gen)
print('字典推导：' + str(d))
print('集合推导：' + str(s))