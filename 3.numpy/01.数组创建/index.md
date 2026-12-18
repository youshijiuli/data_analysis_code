# 数组创建

```python
# 1.基本形式
a = np.array([1, 2, 3])
print("a: ", a)

# 2.多于一个维度
b = np.array([[1, 2], [3, 4]])
print("二个维度数组b:")
print(b)

# 3.最小维度
c = np.array([1, 2, 3, 4, 5], ndmin=2)
print("最小维度数组c: ")
print(c)

# 4.dtype参数
d = np.array([1, 2, 3], dtype=complex)  # 参数类型是complex复数
print("带有dtype参数的数组：", d)

# a:  [1 2 3]
# 二个维度数组b:
# [[1 2]
#  [3 4]]
# 最小维度数组c: 
# [[1 2 3 4 5]]
# 带有dtype参数的数组： [1.+0.j 2.+0.j 3.+0.j]
```







```python

# 1.numpy.empty()创建一个指定的形状(shape),数据类型(dtype)且 未初始化 的数组
x = np.empty(shape=[3, 2], dtype=int)
print("x.empty: ", x)

# 2.numpy.zeros()创建指定大小的数组，数组元素以0来填充
# 2.1默认为浮点数
x = np.zeros(5)
print("0数组：", x)
# 2.2设置类型为整数
y = np.zeros((5,), dtype=np.int8)
print('设置整数的数组：', y)
# 2.3自定义类型
z = np.zeros((2, 2), dtype=[('x', 'i4'), ('y', 'i4')])
print("自定义类型的数组：", z)

# 3. numpy.ones()创建指定形状的数组，数组元素以1来填充。
# 3.1默认为浮点数
x = np.ones(5)
print("ones默认浮点数的1数组：", x)
# 3.2自定义类型
x = np.ones([2, 2], dtype=int)
print("自定义类型的1数组：", x)

# 4.Numpy创建正态分布数组
# 创建randn(size)服从X~N(0, 1)的正态分布随机数组
a = np.random.randn(2, 3)
print("创建randn(size)服从X~N(0, 1)的正态分布随机数组: ", a)

# 5.Numpy创建随机分布整数数组
"""利用 randint([low,high],size) 创建一个整数型指定范围在 [low.high] 之间的数组："""
a = np.random.randint(100, 200, (3, 3))
print("a:", a)

# 6.arange创建数组
a = np.arange(10)
b = np.arange(10, 20)
c = np.arange(10, 20, 2)
print("arange:", a)
print(b)
print(c)
```



```
x.empty:  [[-6917529027641081856 -6917520234128489854]
 [                   4                    8]
 [                  24                    8]]
0数组： [0. 0. 0. 0. 0.]
设置整数的数组： [0 0 0 0 0]
自定义类型的数组： [[(0, 0) (0, 0)]
 [(0, 0) (0, 0)]]
ones默认浮点数的1数组： [1. 1. 1. 1. 1.]
自定义类型的1数组： [[1 1]
 [1 1]]
创建randn(size)服从X~N(0, 1)的正态分布随机数组:  [[ 0.39831685 -0.67549999  1.57415267]
 [ 0.63870426  0.0262867   0.94466523]]
a: [[117 196 176]
 [114 115 160]
 [129 145 143]]
arange: [0 1 2 3 4 5 6 7 8 9]
[10 11 12 13 14 15 16 17 18 19]
[10 12 14 16 18]
```





## 从其他数组中创建

```python
# 1.numpy.asarray(x)将列表转换为ndarray
x = [1, 2, 3]
a = np.asarray(x)
print(a)

# 2.numpy.asarray(x)将元祖转换为ndarray
x = (1, 2, 3)
a = np.asarray(x)
print(a)

# 3.将元祖列表转换为ndarray
# x = [(1, 2, 3), (4, 5)]
# a = np.asarray(x) # 报错

# 4.设置dtype参数
x = [1, 2, 3]
a = np.asarray(x, dtype=float)
print(a)

# 5.numpy.frombuffer()实现动态数组
s = b'Hello World'  # 注意：buffer 是字符串的时候，Python3 默认 str 是 Unicode 类型，所以要转成 bytestring 在原 str 前加上 b。
a = np.frombuffer(s, dtype='S1')
print(a)
# 5.1 实例2
# s = 'Hello World'
# a = np.frombuffer(s, dtype='S1')
# print("非b:", a)  # 会报错：TypeError: a bytes-like object is required, not 'str'

# 6.numpy.fromiter()方法从可迭代对象中建立ndarray对象，返回一维数组
# 使用range函数创建列表对象
list1 = range(5)
print("list1: ", list1)
it = iter(list1)
print(it)
# 使用迭代器创建ndarray
x = np.fromiter(it, dtype=float)
print("x:", x)

# [1 2 3]
# [1 2 3]
# [1. 2. 3.]
# [b'H' b'e' b'l' b'l' b'o' b' ' b'W' b'o' b'r' b'l' b'd']
# list1:  range(0, 5)
# <range_iterator object at 0x7fbb603a69a0>
# x: [0. 1. 2. 3. 4.]
```







