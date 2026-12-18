# 常见API



#### 广播机制

```python
# 1.如果两个数组a和b形状相同，a*b结果是对应元素相乘。
a = np.array([1, 2, 3, 4])
b = np.array([10, 20, 30, 40])
c = a * b
print("c:\n", c)

# 2.当运算中的2个数组形状不同时，numpy将自动触发广播机制。
a = np.array([[0, 0, 0], [10, 10, 10], [20, 20, 20], [30, 30, 30]])
b = np.array([1, 2, 3])
print("a,b维度不同，启动广播机制：a+b:\n", a + b)

# 3.
a = np.array([[0, 0, 0], [10, 10, 10], [20, 20, 20], [30, 30, 30]])
b = np.array([1, 2, 3])
bb = np.tile(b, (4, 1))  # 重复b的各个维度 4 行 1列
print("bb:\n", bb)
print("a + bb:\n", a + bb)
```

```
c:
 [ 10  40  90 160]
a,b维度不同，启动广播机制：a+b:
 [[ 1  2  3]
 [11 12 13]
 [21 22 23]
 [31 32 33]]
bb:
 [[1 2 3]
 [1 2 3]
 [1 2 3]
 [1 2 3]]
a + bb:
 [[ 1  2  3]
 [11 12 13]
 [21 22 23]
 [31 32 33]]
```





#### **np.tile**

`np.tile` 是 NumPy 库中的一个函数，它用于重复数组。这个函数可以沿着指定的轴重复数组中的元素，从而创建一个新的、更大的数组。



```python
Examples
--------
>>> a = np.array([0, 1, 2])
>>> np.tile(a, 2)
array([0, 1, 2, 0, 1, 2])

>>> np.tile(a, (2, 2))
array([[0, 1, 2, 0, 1, 2],
[0, 1, 2, 0, 1, 2]])

>>> np.tile(a, (2, 1, 2))
array([[[0, 1, 2, 0, 1, 2]],
[[0, 1, 2, 0, 1, 2]]])

>>> b = np.array([[1, 2], [3, 4]])
>>> np.tile(b, 2)
array([[1, 2, 1, 2],
[3, 4, 3, 4]])

>>> np.tile(b, (2, 1))
array([[1, 2],
[3, 4],
[1, 2],
[3, 4]])

>>> c = np.array([1,2,3,4])
>>> np.tile(c,(4,1))
array([[1, 2, 3, 4],
[1, 2, 3, 4],
[1, 2, 3, 4],
[1, 2, 3, 4]])
"""
```





#### **np.linspace**



```

# 1.生成0到5的数组
x = np.arange(5)
print(x)

# 2.设置返回类型为float
x = np.arange(5, dtype=float)
print("x:", x)

# 3.设置起始值、终止值步长
x = np.arange(10, 20, 2)
print(x)

# 4.numpy.linspace()函数用于创建一个由等差数列构成的一维数组
# 4.1 设置起始点为1，终止点为10，数列个数为10
a = np.linspace(start=1, stop=10, num=10)
print("等差数列：", a)
# 4.2 设置元素全部是1的等差数列
a = np.linspace(1, 1, 10)
print("元素全部是1的等差数列: ", a)
# 4.3 将endpoint设置为false，不包含终止值
a = np.linspace(10, 20, 5, endpoint=False)
print("将endpoint设置为false，不包含终止值:", a)
# 4.4 将endpoint设置为true，则会包含20，以下实例设置间距
a = np.linspace(1, 10, 10, retstep=True)
print("显示数列的间距：", a)
# 4.5 拓展例子
b = np.linspace(1, 10, 10).reshape(10, 1)
print("b:", b)

# 5.numpy.logsapce()函数用于创建一个等比数列
# 5.1 默认底数是10
a = np.logspace(1.0, 2.0, num=10)
print("等比数列logsapce(): ", a)
# 5.2 将对数的底数设置为2
a = np.logspace(start=0, stop=9, num=10, base=2)
print("将对数的底数设置为2的等比数列：", a)
```





#### `np.ravel`

`np.ravel` 是 NumPy 库中的一个函数，它的作用是将一个多维数组（`ndarray`）变平（flatten）为一个一维数组。换句话说，它按照数组的行优先顺序（C风格）将数组中的元素重新排列成一个一维序列。

```python
numpy.ravel(a, order='C')
```



- **a** : 输入数组。
- **order** : {'C', 'F', 'A', 'K'}，可选。控制数组的变平方式。默认是 'C'，表示按行优先顺序（C风格）变平。如果指定为 'F'，则会按列优先顺序（Fortran风格）变平。'A' 表示将数组以任意方式变平，如果数组已经是一维的，则保持不变。'K' 表示保持原有的子数组的顺序。



- 返回一个新的一维数组，包含从输入数组中按指定顺序排列的元素。



假设你有一个多维数组，你想将其转换为一维数组，但又不想使用索引来手动提取每个元素，这时 `np.ravel` 就非常有用。

```python
import numpy as np

# 创建一个二维数组
a = np.array([[1, 2, 3], [4, 5, 6]])

# 使用 ravel 函数将其变平
flattened = np.ravel(a)

print(flattened)
```

输出将会是：

```
[1 2 3 4 5 6]
```



与 `np.flatten` 的区别：

虽然 `np.ravel` 和 `np.flatten` 都可以用来将多维数组转换为一维数组，但它们之间存在一些差异：

- `np.ravel` 返回的是输入数组的视图（view）或者拷贝，而不是副本（copy）。如果可能，它不会进行数据的复制操作。这意味着，如果输入数组是Fortran顺序的（column-major），那么 `np.ravel` 可能会返回一个拷贝，因为变平操作会改变数组的顺序。
- `np.flatten` 总是返回输入数组的一个副本，即使数组已经是一维的。

因此，如果关心内存使用和性能，并且想要避免不必要的数据复制，`np.ravel` 可能是更好的选择。



示例：

```python
import numpy as np

# 创建一个二维数组
a = np.array([[1, 2, 3], [4, 5, 6]])

# 使用 ravel 函数
flattened = np.ravel(a)

# 原数组修改会影响flattened结果
a[0][0] = 10
print(flattened)  # 输出也会改变 [10 2 3 4 5 6]

# 使用 flatten 函数
flattened_copy = a.flatten()

# 原数组修改不会影响到flattened_copy结果
a[0][0] = 1
print(flattened_copy)  # 输出不变 [10 2 3 4 5 6]
```

在这个例子中，`flattened` 作为 `a` 的视图，当 `a` 发生变化时，`flattened` 也会相应地变化。而 `flattened_copy` 是 `a` 的一个副本，所以修改 `a` 不会影响 `flattened_copy`。





#### 变形

```python
"""一.修改数据形状"""
# 1.1.numpy.reshape:在不改变数据的条件下修改形状
a = np.arange(8)
print("原始数据：\n", a)
b = a.reshape(4, 2)
print("\n修改后的数组：\n", b)

# 1.2.numpy.ndarray.flat:数组元素迭代器
a = np.arange(9).reshape(3, 3)
print("原始数组：")
for row in a:
    print(row)
# 对数组中每个元素都进行处理，可使用flat属性，该属性是一个数组元素迭代器
print("迭代后的数组：")
for element in a.flat:
    print(element)

# 1.3.numpy.ndarray.flatten返回一份数组拷贝，对拷贝所做的修改不会影响原始数组
a = np.arange(8).reshape(2, 4)
print("原始数组：\n", a)
# 默认按行
print("展开的数组：", a.flatten(), "\n")
print("按列顺序展开数组：", a.flatten(order='F'))

# 1.4.numpy.ravel()展平的数组元素
a = np.arange(8).reshape(2, 4)
print("原始数组：\n", a, "\n")
print("默认以行优先C顺序调用ravel()函数之后：", a.ravel(), "\n")
print("按照列优先F顺序调用ravel函数之后：", a.ravel(order='F'))
```

```
原始数据：
 [0 1 2 3 4 5 6 7]

修改后的数组：
 [[0 1]
 [2 3]
 [4 5]
 [6 7]]
原始数组：
[0 1 2]
[3 4 5]
[6 7 8]
迭代后的数组：
0
1
2
3
4
5
6
7
8
原始数组：
 [[0 1 2 3]
 [4 5 6 7]]
展开的数组： [0 1 2 3 4 5 6 7] 

按列顺序展开数组： [0 4 1 5 2 6 3 7]
原始数组：
 [[0 1 2 3]
 [4 5 6 7]] 

默认以行优先C顺序调用ravel()函数之后： [0 1 2 3 4 5 6 7] 

按照列优先F顺序调用ravel函数之后： [0 4 1 5 2 6 3 7]
```







#### 翻转数组

```
# 2.1 numpy.tranpose()函数用于对换数组的维度
a = np.arange(12).reshape(3, 4)
print("原始数组：\n", a, "\n")
print("对换数组：\n", np.transpose(a), "\n")
# 2.1.1 numpy.ndarray.T 类似numpy.transpose
print("转置数组a.T：\n", a.T)

# 2.2 numpy.rollaxis()函数向后滚动特定的轴到一个特定位置
# 创建了三维数组ndarray
a = np.arange(8).reshape((2, 2, 2))
print("三维数组：\n", a, "\n")
# 将轴2滚动到轴0（宽度到深度）
print("调用rollaxis函数()：\n", np.rollaxis(a, 2))
# 将轴0滚动到轴1：（宽度到高度）
print("\n调用rollaxis()函数：\n", np.rollaxis(a, 2, 1))

# 2.3 numpy.swapaxes()函数用于交换数组的两个轴
# 创建了三维数组ndarray
a = np.arange(8).reshape((2, 2, 2))
print("三维数组：\n", a, "\n")
# 现在交换轴0（深度方向）到轴2（宽度方向）
print("调用swapaxes()函数后的数组：\n", np.swapaxes(a, 2, 0))
```



#### 修改数组维度

```
# 3.1 numpy.broadcast()产生模仿广播的对象
x = np.array([[1], [2], [3]])
y = np.array([4, 5, 6])
# 对y广播x
b = np.broadcast(x, y)
# 它拥有iterator属性，基于自身组件的迭代器元祖
print("对y广播x:")
r, c = b.iters
print(next(r), next(c))
print(next(r), next(c), "\n")
# shape属性返回广播对象的形状
print("广播对象的形状：")
b = np.broadcast(x, y)
c = np.empty(b.shape)
print("手动使用broadcast将x与y相加：")
print(c.shape, "\n")
c.flat = [u + v for (u, v) in b]
print("调用flat函数：", c, "\n")
# 获得了和NumPy内建的广播支持相同的结果
print('x与y的和：\n', x + y)

# 3.2 numpy.broadcast_to() 函数将数组广播到新形状。
a = np.arange(4).reshape(1, 4)
print("原数组：\n", a, "\n")
print("调用broadcast_to函数后：\n", np.broadcast_to(a, (4, 4)))

# 3.3 numpy.expand_dims()通过在指定位置插入新的轴来扩展数组形状
x = np.array([[1, 2], [3, 4]])
print("数组x:\n", x, "\n")
y = np.expand_dims(x, axis=0)
print("数组y：\n", y, "\n")
print("数组x和y的形状：\n")
print(x.shape, y.shape, "\n")
# 在位置1插入轴
y = np.expand_dims(x, axis=1)
print("在位置1插入轴之后的数组y:\n", y, "\n")
print("x.ndim和y。ndim: \n", x.ndim, y.ndim, "\n")
print("x.shape和y.shape:", x.shape, y.shape)

# 3.4 numpy.squeeze()函数从给定数组的形状中删除一维的条目。
x = np.arange(9).reshape((1, 3, 3))
print("x:\n", x, "\n")
y = np.squeeze(x)
print("y:\n", y)
print("数组x和y的形状：", x.shape, y.shape)
```











#### 连接数组

```
# 4.1 numpy.concatenate()函数用于沿指定轴连接相同形状的两个或多个数组。
a = np.array([[1, 2], [3, 4]])
print("第一个数组：\n", a, "\n")
b = np.array([[5, 6], [7, 8]])
print("第二个数组：\n", b)
# 两个数组的维度相同
print("沿轴0连接两个数组：\n", np.concatenate((a, b), axis=0), "\n")
print("沿轴1连接两个数组：\n", np.concatenate((a, b), axis=1))

# 4.2 numpy.stack()函数用于沿新轴连接数组序列
a = np.array([[1, 2], [3, 4]])
print("第一个数组：\n", a, "\n")
b = np.array([[5, 6], [7, 8]])
print("第二个数组：\n", b, "\n")
print("沿轴0堆叠两个数组：\n", np.stack(arrays=(a, b), axis=0), "\n")
print("沿轴1堆叠两个数组：\n", np.stack(arrays=(a, b), axis=1), "\n")

# 4.3 numpy.hstack()函数通过水平堆叠来生成数组
a = np.array([[1, 2], [3, 4]])
print("第一个数组：\n", a, "\n")
b = np.array([[5, 6], [7, 8]])
print("第二个数组：\n", b, "\n")
print("水平堆叠：\n", np.hstack((a, b)), "\n")

# 4.4 numpy.vstack()函数通过垂直来生成数组
a = np.array([[1, 2], [3, 4]])
print("第一个数组：\n", a, "\n")
b = np.array([[5, 6], [7, 8]])
print("第二个数组：\n", b, "\n")
print("竖直堆叠：\n", np.vstack((a, b)), "\n")
```

```
第一个数组：
 [[1 2]
 [3 4]] 

第二个数组：
 [[5 6]
 [7 8]]
沿轴0连接两个数组：
 [[1 2]
 [3 4]
 [5 6]
 [7 8]] 

沿轴1连接两个数组：
 [[1 2 5 6]
 [3 4 7 8]]
第一个数组：
 [[1 2]
 [3 4]] 

第二个数组：
 [[5 6]
 [7 8]] 

沿轴0堆叠两个数组：
 [[[1 2]
  [3 4]]

 [[5 6]
  [7 8]]] 

沿轴1堆叠两个数组：
 [[[1 2]
  [5 6]]

 [[3 4]
  [7 8]]] 

第一个数组：
 [[1 2]
 [3 4]] 

第二个数组：
 [[5 6]
 [7 8]] 

水平堆叠：
 [[1 2 5 6]
 [3 4 7 8]] 

第一个数组：
 [[1 2]
 [3 4]] 

第二个数组：
 [[5 6]
 [7 8]] 

竖直堆叠：
 [[1 2]
 [3 4]
 [5 6]
 [7 8]] 
```



#### 分割数组

```
# 5.1 numpy.split()函数沿特定的轴将数组分割为子数组
a = np.arange(9)
print("第一个数组：\n", a, "\n")
print("将数组分为3个大小相等的子数组：\n", np.split(ary=a, indices_or_sections=3, axis=0), "\n")
print("将数组在一维数组中标明的位置分割：\n", np.split(ary=a, indices_or_sections=[4, 7], axis=0), "\n")

# 5.2 numpy.hsplit()函数用于水平分割数组，通过指定要返回的相同形状的数组数量来拆分原数组
# numpy.floor() 返回小于或者等于指定表达式的最大整数，即向下取整
harr = np.floor(10 * np.random.random((2, 6)))  # random.random()返回[0, 1)区间的浮点数
# print("hsplit: \n", np.floor(10 * np.random.random((2, 6))))
print("原harr:\n", harr, "\n")
print("拆分后：", np.hsplit(harr, 2))
print("拆分后：", np.hsplit(harr, 3))
```



#### 数组元素的添加与删除

```
# 6.1 numpy.resize()返回指定大小的新数组
a = np.array([[1, 2, 3], [4, 5, 6]])
print("第一个数组：\n", a, "\n")
print("第一个数组的形状：\n", a.shape, "\n")
b = np.resize(a, (3, 2))
print("第二个数组：\n", b, "\n")
print("第二个数组的形状：\n", b.shape, "\n")
# 修改第二个数组的大小，a的第一行在b中重复出现，因为尺寸变大了
print("修改第二个数组的大小：\n", np.resize(a, (3, 3)))

# 6.1 numpy.append()在数组的末尾添加值
a = np.array([[1, 2, 3], [4, 5, 6]])
print("第一个数组：\n", a, "\n")
print("想数组添加元素：\n", np.append(a, [7, 8, 9, 10]), "\n")
print("沿轴0添加元素：\n", np.append(a, [[7, 8, 9]], axis=0))
print("沿轴1添加元素：\n", np.append(a, [[5, 5, 5], [7, 8, 9]], axis=1))

# 6.2 numpy.insert()在给定索引之前，沿给定轴在输入数组中插入值
a = np.array([[1, 2], [3, 4], [5, 6]])
print("第一个数组：\n", a, "\n")
print("未传递axis参数，在插入之前输入数据会被展开：\n", np.insert(a, 3, [11, 12]), "\n")
print("传递了axis参数，会广播值数组来配输入数组。")
print("沿轴0广播：\n", np.insert(a, 1, [11], axis=0), "\n")
print("沿轴1广播：\n", np.insert(a, 1, 11, axis=1), "\n")

# 6.3 numpy.delete()删掉某个轴的子数组，并返回删除后的新数组
a = np.arange(12).reshape(3, 4)
print("第一个数组：\n", a, "\n")
print("未传递axis参数，在插入之前输入数据会被展开：\n", np.delete(a, 5), "\n")
print("删除第二列：\n", np.delete(a, 1, axis=1), "\n")
print("包含从数组中删除的替代值的切片：")
a = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(a[::2])
print(np.s_[::2])
s = slice(0, len(a), 2)  # 从索引 2 开始到索引 7 停止，间隔为2
print(np.delete(a, s))

# 6.3 numpy.unique()用于去除数组中的重复元素
a = np.array([5, 2, 6, 2, 7, 5, 6, 8, 2, 9])
print("第一个数组：\n", a, "\n")
print("第一个数组的去重值：\n", np.unique(a), "\n")
print("保留的-去重数组的索引数组：")
u, indices = np.unique(a, return_index=True)
print("indices:", indices, "\n")
print("去掉的-去重数组的下标：")
u, indices = np.unique(a, return_inverse=True)
print("u:", u)
print("indices:", indices)
print("使用下标重构原数组：", u[indices], "\n")
print("保留的-返回去重元素的重复数量")
u, indices = np.unique(a, return_counts=True)
print("u:", u)
print("indices:", indices)
```





#### 排序

```
# 1.numpy.sort()返回输入数组的排序副本
a = np.array([[3, 7], [9, 1]])
print("我们的数组：\n", a, "\n")
print("调用 sort() 函数：")
print(np.sort(a), "\n")
print('按列排序：')
print(np.sort(a, axis=0), "\n")
# 在 sort 函数中排序字段
dt = np.dtype([('name', 'S10'), ('age', int)])
a = np.array([("raju", 21), ("anil", 25), ("ravi", 17), ("amar", 27)], dtype=dt)
print("我们的数组：\n", a, "\n")
print("按name排序：")
print(np.sort(a, order='name'))

# 2.numpy.argsort()返回的是数组值从小到大的索引值
x = np.array([3, 1, 2])
print("我们的数组：\n", a, "\n")
print('对 x 调用 argsort() 函数：')
y = np.argsort(x)
print(y, "\n")
print('以排序后的顺序重构原数组：')
print(x[y], "\n")
print('使用循环重构原数组：')
for i in y:
    print(x[i], end=" ")

# 3.numpy.lexsort()对多个序列进行排序
nm = ('raju', 'anil', 'ravi', 'amar')
dv = ('f.y.', 's.y.', 's.y.', 'f.y.')
ind = np.lexsort((dv, nm))
print("(dv, nm):", (dv, nm))
print('调用 lexsort() 函数：')
print("索引ind:", ind)
print('使用这个索引来获取排序后的数据：')
print([nm[i] + ", " + dv[i] for i in ind])

# 3.1 lexsort()实现多列成绩排序问题
# 录入了四位同学的成绩，按照总分排序，总分相同时语文高的优先
math = (10, 20, 50, 10)
chinese = (30, 50, 40, 60)
total = (40, 70, 90, 70)
# 将优先级高的项放在后面
ind = np.lexsort((math, chinese, total))  # 只返回顺序索引
print("ind-scores: ", ind)
for i in ind:
    print(total[i], chinese[i], math[i])
# 注释：输出，是按总成绩排序，相同时语文成绩优先级更高:

# 4.numpy.sort_complex()复数排序
print("复数数组的排序：", np.sort_complex([5, 3, 6, 2, 1]))
print("复数数组的排序：", np.sort_complex([1+2j, 2-1j, 3-2j, 3-3j, 3+5j]))

# 5.numpy.partition()指定一个数，对数组进行分区
a = np.array([3, 4, 2, 1])
print("partition()数组分区：", np.partition(a, 3))
print(np.partition(a, (1, 3)))  # 小于 1 的在前面，大于 3 的在后面，1和3之间的在中间

# 6.numpy.argpartition()可以通过关键字 kind 指定算法沿着指定轴对数组进行分区
arr = np.array([46, 57, 23, 39, 1, 10, 0, 120])
print("argpartition()", arr[np.argpartition(arr, 2)[2]])
print("argpartition()", arr[np.argpartition(arr, -2)[-2]])

# 7.numpy.argmax() 和 numpy.argmin()函数分别沿给定轴返回最大和最小元素的索引
a = np.array([[30, 40, 70], [80, 20, 10], [50, 90, 60]])
print("我们的数组：\n", a, "\n")
print('调用 argmax() 函数：')
print(np.argmax(a), "\n")
print('展开数组：', a.flatten(), "\n")
print('沿轴 0 的最大值索引：')
maxindex = np.argmax(a, axis=0)
print("maxindex:", maxindex, "\n")
print('沿轴 1 的最大值索引：')
maxindex = np.argmax(a, axis=1)
print(maxindex, "\n")
print('调用 argmin() 函数：')
minindex = np.argmin(a)
print("min_index:", minindex, "\n")
print('展开数组中的最小值：')
print(a.flatten()[minindex], "\n")
print('沿轴 0 的最小值索引：')
minindex = np.argmin(a, axis=0)
print(minindex, "\n")
print("沿轴1的最小值索引：")
minindex = np.argmin(a, axis=1)
print(minindex)

```





#### 条件筛选

```

# 8.numpy.nonzero()返回输入数组中非零元素的索引
a = np.array([[30, 40, 0], [0, 20, 10], [50, 0, 60]])
print("我们的数组：\n", a, "\n")
print('调用 nonzero() 函数：')
print(np.nonzero(a))  # 竖着看输出两个的两行一维数组，即(0,0), (0,1)
print('使用这些索引来获取满足条件的元素：')
print(a[np.nonzero(a)])

# 9.numpy.where()返回输入数组中满足给定条件的元素的索引
x = np.arange(9.).reshape(3, 3)
print("我们的数组：\n", x, "\n")
print('大于 3 的元素的索引：')
y = np.where(x > 3)
print(y)
print('使用这些索引来获取满足条件的元素：')
print(x[y])

# 10.numpy.extract()根据某个条件从数组中抽取元素，返回满条件的元素
# 定义条件, 选择偶数元素
condition = np.mod(x, 2) == 0
print('按元素的条件值：')
print(condition)
print('使用条件提取元素：')
print(np.extract(condition, x))

```









#### 数组的复制

```python
"""一.无复制"""
a = np.arange(6)
print("我们的数组：\n", a)
print('调用 id() 函数：')
print(id(a))
print('a 赋值给 b：')
b = a
print("b:\n", b)
print('b 拥有与a相同的 id()：')
print(id(b))
print('修改 b 的形状：')
b.shape = (3, 2)
print(b)
print('a 的形状也修改了：')
print(a)

"""二.视图或潜拷贝"""
# 2.1 numpy.view()创建一个新的数组对象，该方法创建的新数组的维数更改不会更改原始数据的维数
# 最开始 a 是个 3X2 的数组
a = np.arange(6).reshape(3, 2)
print("我们的数组：\n", a)
print('创建 a 的视图：')
b = a.view()
print("b:\n", b)
print('两个数组的 id() 不同：')
print('a 的 id()：', id(a))
print('b 的 id()：', id(b))
# 修改 b 的形状，并不会修改 a
b.shape = (2, 3)
print('b修改后的形状：\n', b)
print('a的形状：\n', a)

# 2.2 使用切片创建视图修改数据会影响到原始数组
arr = np.arange(12)
print("我们的数组：\n", arr)
print('创建切片：')
a = arr[3:]
print(a)
b = arr[3:]
a[1] = 123
b[2] = 234
print("切片修改后的数组：\n", arr)
print(id(a), id(b), id(arr[3:]))

"""三.副本或深拷贝"""
a = np.array([[10, 10], [2, 3], [4, 5]])
print("我们的数组：\n", a)
print('创建 a 的深层副本：')
b = a.copy()
print('数组 b：')
print("b:", b)
# b 与 a 不共享任何内容
print('我们能通过写入 b 来写入 a 吗？')
print("b is a?", b is a)
print('修改 b 的内容：')
b[0, 0] = 100
print('修改后的数组 b：')
print(b)
print('a 保持不变：')
print(a)
```



```
我们的数组：
 [0 1 2 3 4 5]
调用 id() 函数：
140632543680944
a 赋值给 b：
b:
 [0 1 2 3 4 5]
b 拥有与a相同的 id()：
140632543680944
修改 b 的形状：
[[0 1]
 [2 3]
 [4 5]]
a 的形状也修改了：
[[0 1]
 [2 3]
 [4 5]]
我们的数组：
 [[0 1]
 [2 3]
 [4 5]]
创建 a 的视图：
b:
 [[0 1]
 [2 3]
 [4 5]]
两个数组的 id() 不同：
a 的 id()： 140632545711504
b 的 id()： 140632577399792
b修改后的形状：
 [[0 1 2]
 [3 4 5]]
a的形状：
 [[0 1]
 [2 3]
 [4 5]]
我们的数组：
 [ 0  1  2  3  4  5  6  7  8  9 10 11]
创建切片：
[ 3  4  5  6  7  8  9 10 11]
切片修改后的数组：
 [  0   1   2   3 123 234   6   7   8   9  10  11]
140632577399312 140632545711504 140632545711888
我们的数组：
 [[10 10]
 [ 2  3]
 [ 4  5]]
创建 a 的深层副本：
数组 b：
b: [[10 10]
 [ 2  3]
 [ 4  5]]
我们能通过写入 b 来写入 a 吗？
b is a? False
修改 b 的内容：
修改后的数组 b：
[[100  10]
 [  2   3]
 [  4   5]]
a 保持不变：
[[10 10]
 [ 2  3]
 [ 4  5]]
```

