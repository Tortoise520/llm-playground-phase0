
#-------------list-----------------
a = [1, 2, 3]
a.append(4)
a.insert(0, 0)

a.pop() # 默认删除最后一个元素
a.pop(1) # 删除指定位置的元素

print(a[0])
print(a[1:3]) # 切片

print(4 in a)

a.sort() # 正序排序
a.reverse() # 倒序排序

print(len(a)) # 获取长度

#-------------tuple-----------------
t = (1, 2, 3)
print(t[0])
a, b, c = t # 解包
x, *rest = t # x=1 rest=(2, 3)
single = (1,) # 单个元素的元组需要加逗号
empty = () # 空元组

# tuple（元组）本身结构不可变，但是元组中的元素可以改变
t = ([1,2],)
t[0].append(3)

# 多返回值本身就是tuple
def f(): return 1, 2
a, b = f()

#-------------dict-----------------

# 可变、插入有序，key唯一可哈希
d = {'a': 1, 'b': 2}
d['c'] = 3
z = d.get('z', 0) # 不存在返回默认值
print('z = ' + str(z))
'a' in d # 判断key是否存在
d.keys(); d.values();d.items() # 获取key、value、item列表
for k, v in d.items(): ...

# 合并dict
d1 = {'a': 1, 'b': 2}
d2 = {'c': 3, 'd': 4}
d3 = d1 | d2 # 返回新dict
d1 |= d2 # 合并到d1
# 推导式
{k: v *2 for k, v in d.items()}

# **键必须可哈希**（int/str/tuple 可；list/dict/set 不可）：
d[[1,2]] = 1     # TypeError: unhashable type: 'list'
d[(1,2)] = 1     # OK，tuple 可哈希

#-------------set-----------------
s = {1, 2, 3}
s.add(4)
s.remove(4) # 不存在会报错
s.discard(4) # 不存在不会报错
1 in s # 判断元素是否存在
# 集合运算
s1 = {1, 2, 3}
s2 = {2, 3, 4}
s1 & s2 # 交集
s1 | s2 # 并集
s1 - s2 # 差集
s1 ^ s2 # 对称差集

# 去重
lst = [1, 2, 2, 3, 1, 4]
result = list(set(lst))
print(result)  # 顺序不确定，如 [1, 2, 3, 4]