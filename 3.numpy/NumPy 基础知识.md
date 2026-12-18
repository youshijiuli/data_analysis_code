# NumPy

NumPy 是 Python 中科学计算的核心库。它提供了一个高性能的多维数组对象，以及用于处理这些数组的工具。

### 数组（Arrays）
numpy 数组是一个值网格，所有类型都相同，并由非负整数元组索引。维数是数组的排名；数组的形状是一个整数元组，给出了每个维度的数组大小。

我们可以从嵌套的 Python 列表初始化 numpy 数组，并使用方括号访问元素：


```python
import numpy as np
a = np.array([1, 2, 3])
print(type(a))
print(a.shape)
print(a[0], a[1], a[2])
a[0] = 5
print(a)

b = np.array([[1, 2, 3], [4, 5, 6]])
print(b.shape)
print(b[0, 0], b[0, 1], b[1, 0])
```

    <class 'numpy.ndarray'>
    (3,)
    1 2 3
    [5 2 3]
    (2, 3)
    1 2 4



```python
# NumPy 创建数组的函数
a = np.zeros((2, 2))
print(a)

b = np.ones((1, 2))
print(b)

c = np.full((2, 2), 7)
print(c)

d = np.eye(2)
print(d)

e = np.random.random((2, 2))
print(e)
```

    [[0. 0.]
     [0. 0.]]
    [[1. 1.]]
    [[7 7]
     [7 7]]
    [[1. 0.]
     [0. 1.]]
    [[0.76123235 0.17671343]
     [0.2039839  0.4767574 ]]


### 数组索引
NumPy 提供了几种索引数组的方法

#### 切片（Slicing）
与 Python 列表类似，可以对 numpy 数组进行切片。由于数组可能是多维的，因此必须为数组的每个维指定一个切片：


```python
a = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
b = a[:2, 1:3]
print(a)
print(b)
print(a[0, 1])
b[0, 0] = 77
print(a[0, 1])
```

    [[ 1  2  3  4]
     [ 5  6  7  8]
     [ 9 10 11 12]]
    [[2 3]
     [6 7]]
    2
    77



```python
# 可以将整数索引与切片混合使用
# 但是，这样做会产生比原始数组更低级别的数组
a = np.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
row_r1 = a[1, :]
row_r2 = a[1:2, :]
print(row_r1, row_r1.shape)
print(row_r2, row_r2.shape)

col_r1 = a[:, 1]
col_r2 = a[:, 1:2]
print(col_r1, col_r1.shape)
print(col_r2, col_r2.shape)
```

    [5 6 7 8] (4,)
    [[5 6 7 8]] (1, 4)
    [ 2  6 10] (3,)
    [[ 2]
     [ 6]
     [10]] (3, 1)


#### 整数数组索引
使用切片索引到 numpy 数组时，生成的数组视图将始终是原始数组的子数组。
相反，整数数组索引允许你使用另一个数组中的数据构造任意数组。


```python
a = np.array([[1, 2], [3, 4], [5, 6]])
print(a[[0, 1, 2], [0, 1, 0]])
print(np.array([a[0, 0], a[1, 1], a[2, 0]]))
print(a[[0, 0], [1, 1]])
print(np.array([a[0, 1], a[0, 1]]))
```

    [1 4 5]
    [1 4 5]
    [2 2]
    [2 2]



```python
# 整数数组索引的一个有用技巧是从矩阵的每一行中选择或改变一个元素：
a = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
print(a)

b = np.array([0, 2, 0, 1])
print(a[np.arange(4), b])

a[np.arange(4), b] += 10
print(a)
```

    [[ 1  2  3]
     [ 4  5  6]
     [ 7  8  9]
     [10 11 12]]
    [ 1  6  7 11]
    [[11  2  3]
     [ 4  5 16]
     [17  8  9]
     [10 21 12]]


#### 布尔数组索引
布尔数组索引允许你选择数组的任意元素。
通常，这种类型的索引用于选择满足某些条件的数组元素。


```python
a = np.array([[1, 2], [3, 4], [5, 6]])
bool_idx = (a > 2)
print(bool_idx)
print(a[bool_idx])
print(a[a > 2])
```

    [[False False]
     [ True  True]
     [ True  True]]
    [3 4 5 6]
    [3 4 5 6]


### 数据类型
每个 numpy 数组都是相同类型元素的网格。NumPy 提供了一组可用于构造数组的大量数值数据类型。NumPy 在创建数组时尝试猜测数据类型，但构造数组的函数通常还包含一个可选参数来显式指定数据类型。


```python
x = np.array([1, 2])
print(x.dtype)

x = np.array([1.0, 2.0])
print(x.dtype)

x = np.array([1, 2], dtype = np.int64)
print(x.dtype)
```

    int32
    float64
    int64


### 数组中的数学
基本数学函数在数组上以元素方式运行，既可以作为运算符重载，也可以作为 numpy 模块中的函数：


```python
x = np.array([[1, 2], [3, 4]], dtype = np.float64)
y = np.array([[5, 6], [7, 8]], dtype = np.float64)

print(x + y)
print(np.add(x, y))

print(x - y)
print(np.subtract(x, y))

print(x * y)
print(np.multiply(x, y))

print(x / y)
print(np.divide(x, y))

print(np.sqrt(x))
```

    [[ 6.  8.]
     [10. 12.]]
    [[ 6.  8.]
     [10. 12.]]
    [[-4. -4.]
     [-4. -4.]]
    [[-4. -4.]
     [-4. -4.]]
    [[ 5. 12.]
     [21. 32.]]
    [[ 5. 12.]
     [21. 32.]]
    [[0.2        0.33333333]
     [0.42857143 0.5       ]]
    [[0.2        0.33333333]
     [0.42857143 0.5       ]]
    [[1.         1.41421356]
     [1.73205081 2.        ]]


\* 是元素乘法，而不是矩阵乘法。我们使用 **dot** 函数来计算向量的内积，将向量乘以矩阵。
**dot** 既可以作为 numpy 模块中的函数，也可以作为数组对象的实例方法。


```python
x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6], [7, 8]])

v = np.array([9, 10])
w = np.array([11, 12])

print(v.dot(w))
print(np.dot(v, w))

print(x.dot(v))
print(np.dot(x, v))

print(x.dot(y))
print(np.dot(x, y))
```

    219
    219
    [29 67]
    [29 67]
    [[19 22]
     [43 50]]
    [[19 22]
     [43 50]]



```python
x = np.array([[1, 2], [3, 4]])

print(np.sum(x))
print(np.sum(x, axis = 0))
print(np.sum(x, axis = 1))
```

    10
    [4 6]
    [3 7]



```python
# 转置一个矩阵，需要使用一个数组对象的 **T** 属性：
x = np.array([[1, 2], [3, 4]])
print(x)

print(x.T)

v = np.array([1, 2, 3])
print(v)
print(v.T)
```

    [[1 2]
     [3 4]]
    [[1 3]
     [2 4]]
    [1 2 3]
    [1 2 3]


### 广播（Broadcasting）
广播是一种强大的机制，它允许 numpy 在执行算法运算时使用不同形状的数组。
通常，我们有一个较小的数组和一个较大的数组，我们希望多次使用较小的数组来对较大的数组执行一些操作。


```python
# 假设要向矩阵的每一行添加一个常数向量
x = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
v = np.array([1, 0, 1])
y = np.empty_like(x)

for i in range(4):
    y[i, :] = x[i, :] + v

print(y)
```

    [[ 2  2  4]
     [ 5  5  7]
     [ 8  8 10]
     [11 11 13]]



```python
# 当矩阵 x 非常大时，在 Python 中计算显式循环可能会很慢
# 向矩阵 x 的每一行添加向量 v 等同于通过垂直堆叠多个 v 副本来形成矩阵 vv
# 然后执行元素的求和 x 和 vv。

x = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
v = np.array([1, 0, 1])
vv = np.tile(v, (4, 1))
print(vv)

y = x + vv
print(y)
```

    [[1 0 1]
     [1 0 1]
     [1 0 1]
     [1 0 1]]
    [[ 2  2  4]
     [ 5  5  7]
     [ 8  8 10]
     [11 11 13]]



```python
# NumPy 广播允许我们在不实际创建 v 的多个副本的情况下执行此计算
x = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]])
v = np.array([1, 0, 1])
y = x + v
print(y)
```

    [[ 2  2  4]
     [ 5  5  7]
     [ 8  8 10]
     [11 11 13]]


将两个数组一起广播遵循以下规则：

- 1、如果数组不具有相同的 rank，则将较低等级数组的形状添加 1，直到两个形状具有相同的长度。

- 2、如果两个数组在维度上具有相同的大小，或者如果其中一个数组在该维度中的大小为 1，则称这两个数组在维度上是兼容的。

- 3、如果数组在所有维度上兼容，则可以一起广播。

- 4、广播之后，每个阵列的行为就好像它的形状等于两个输入数组的形状的元素最大值。

- 5、在一个数组的大小为 1 且另一个数组的大小大于 1 的任何维度中，第一个数组的行为就像沿着该维度复制一样。


```python
v = np.array([1, 2, 3])
w = np.array([4, 5])
print(np.reshape(v, (3, 1)) * w)

x = np.array([[1, 2, 3], [4, 5, 6]])
print(x + v)

print((x.T + w).T)
print(x + np.reshape(w, (2, 1)))
print(x * 2)
```

    [[ 4  5]
     [ 8 10]
     [12 15]]
    [[2 4 6]
     [5 7 9]]
    [[ 5  6  7]
     [ 9 10 11]]
    [[ 5  6  7]
     [ 9 10 11]]
    [[ 2  4  6]
     [ 8 10 12]]


广播通常会使得代码更简洁、效率更高，所以要尽可能地使用它

