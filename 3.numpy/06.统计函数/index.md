# 函数



## 数学函数

```python
# 1.三角函数：sin(), cos(), tan()
a = np.array([0, 30, 45, 60, 90])
print("不同角度的正弦值：")
# 通过乘 pi / 180 转化为弧度
print(np.sin(a * np.pi/180), "\n")
print("数组中角度的余弦值：")
print(np.cos(a * np.pi/180), "\n")
print("数组中角度的正切值：")
print(np.tan(a * np.pi / 180))

# 2.反三角函数arcsin(), arccos(), arctan()
print("含有正弦值的数组：")
sin = np.sin(a*np.pi/180)
print(sin, "\n")
print("计算角度的反正弦，返回值以弧度为单位：")
inv = np.arcsin(sin)
print(inv, "\n")
print('arccos和arctan函数行为类似：')
cos = np.cos(a*np.pi/180)
print(cos, "\n")
print("反余弦：")
inv = np.arccos(cos)
print(inv, "\n")
print("角度制单位：")
print(np.degrees(inv), "\n")
print('tan函数：')
tan = np.tan(a*np.pi/180)
print(tan, "\n")
print('反正切：')
inv = np.arctan(tan)
print(inv, "\n")
print("角度制单位：")
print(np.degrees((inv)))

# 3. 舍入函数 numpy.around()返回指定数字的四舍五入值
a = np.array([1.0, 5.55, 123, 0.567, 25.532])
print("原数组：", a, "\n")
print("舍入后：\n", np.around(a))
print("舍入后：\n", np.around(a, decimals=1))
print("舍入后：\n", np.around(a, decimals=-1))  # 若值为-n，则对小数点左边第n位近似；

# 4. numpy.floor()返回小于或等于指定表达式的最大整数，即向下取整
a = np.array([-1.7, 1.5, -0.2, 0.6, 10])
print("提供的数组：\n", a, "\n")
print("修改后的数组：", np.floor(a))

# 5.numpy.ceil()返回大于或等于指定表达式的最小整数，即向上取整
print("修改后的数组：")
print(np.ceil(a))
```







## 统计函数

```python
# 1.numpy.amin() 和 numpy.amax()用于计算数组中的元素沿指定轴的最大、最小值。
a = np.array([[3, 7, 5], [8, 4, 3], [2, 4, 9]])
print("我们的数组：\n", a, "\n")
print("调用amin():\n", np.amin(a, 1), "\n")  # 沿轴1找到最小值
print("再次调用amin():")
print(np.amin(a, 0), "\n")
print("调用amax():")
print(np.amax(a), "\n")  # 如果不写轴参数，则默认找到数组中最大值
print("再次调用amax():")
print(np.amax(a, axis=0))

# 2.numpy.ptp()计算数组中最大值与最小值的差（最大值 - 最小值）
print("调用ptp():")
print(np.ptp(a), "\n")
print("沿轴1调用ptp():")
print(np.ptp(a, axis=1), "\n")
print("沿轴0调用ptp():")
print(np.ptp(a, axis=0))

# 3.numpy.percentile()百分位数
a = np.array([[10, 7, 4], [3, 2, 1]])
print("我们的数组：\n", a)
print("调用percentile():")
# 3.1 50% 的分位数，就是 a 里排序之后的中位数
print(np.percentile(a, 50))
# 3.2 axis为0
print(np.percentile(a, 50, axis=0))
# 3.3 axis为1
print(np.percentile(a, 50, axis=1))
# 3.4 保持维度不变
print(np.percentile(a, 50, axis=1, keepdims=True))

# 4.numpy.median()用于计算数组 a 中元素的中位数（中值）
a = np.array([[30, 65, 70], [80, 95, 10], [50, 90, 60]])
print("我们的数组：\n", a, "\n")
print("调用median():")
print(np.median(a), "\n")
print("沿轴0调用median():\n", np.median(a, axis=0), "\n")
print("沿轴1调用median():\n", np.median(a, axis=1), "\n")

# 5.numpy.mean()返回数组中元素的算术平均值
a = np.array([[1, 2, 3], [3, 4, 5], [4, 5, 6]])
print("我们的数组：\n", a, "\n")
print("调用mean():")
print(np.mean(a), "\n")
print('沿轴 0 调用 mean() 函数：')
print(np.mean(a, axis=0), "\n")
print('沿轴 1 调用 mean() 函数：')
print(np.mean(a, axis=1))

# 6.numpy.average()
a = np.array([1, 2, 3, 4])
print("我们的数组：\n", a, "\n")
print('调用 average() 函数：')
print(np.average(a), "\n")
# 不指定权重时相当于 mean 函数
wts = np.array([4, 3, 2, 1])
print('再次调用 average() 函数：')
print(np.average(a, weights=wts), "\n")
# 如果 returned 参数设为 true，则返回权重的和
print('权重的和：')
print(np.average([1, 2, 3, 4], weights=[4, 3, 2, 1], returned=True))
# 6.1 在多维数组中，可以指定用于计算的轴
a = np.arange(6).reshape(3, 2)
print("我们的数组：\n", a, "\n")
print('修改后的数组：')
wt = np.array([3, 5])
print(np.average(a, axis=1, weights=wt), "\n")
print('修改后的数组：')
print(np.average(a, axis=1, weights=wt, returned=True))

# 7.标准差
print("数组标准差：", np.std([1, 2, 3, 4]))

# 8.方差
print(np.var([1, 2, 3, 4]))
```

```
我们的数组：
 [[3 7 5]
 [8 4 3]
 [2 4 9]] 

调用amin():
 [3 3 2] 

再次调用amin():
[2 4 3] 

调用amax():
9 

再次调用amax():
[8 7 9]
调用ptp():
7 

沿轴1调用ptp():
[4 5 7] 

沿轴0调用ptp():
[6 3 6]
我们的数组：
 [[10  7  4]
 [ 3  2  1]]
调用percentile():
3.5
[6.5 4.5 2.5]
[7. 2.]
[[7.]
 [2.]]
我们的数组：
 [[30 65 70]
 [80 95 10]
 [50 90 60]] 

调用median():
65.0 

沿轴0调用median():
 [50. 90. 60.] 

沿轴1调用median():
 [65. 80. 60.] 

我们的数组：
 [[1 2 3]
 [3 4 5]
 [4 5 6]] 

调用mean():
3.6666666666666665 

沿轴 0 调用 mean() 函数：
[2.66666667 3.66666667 4.66666667] 

沿轴 1 调用 mean() 函数：
[2. 4. 5.]
我们的数组：
 [1 2 3 4] 

调用 average() 函数：
2.5 

再次调用 average() 函数：
2.0 

权重的和：
(2.0, 10.0)
我们的数组：
 [[0 1]
 [2 3]
 [4 5]] 

修改后的数组：
[0.625 2.625 4.625] 

修改后的数组：
(array([0.625, 2.625, 4.625]), array([8., 8., 8.]))
数组标准差： 1.118033988749895
1.25
```





## 线性代数函数

```python
# 1.numpy.dot()两个数组的点积，即元素对应相乘。
a = np.array([[1, 2], [3, 4]])
b = np.array([[11, 12], [13, 14]])
print("dot:", np.dot(a, b))  # 矩阵乘积
"""计算式：[[1*11+2*13, 1*12+2*14],[3*11+4*13, 3*12+4*14]]"""

# 2.numpy.vdot()两个向量的点积
print("vdot将数组展开计算内积-对应元素相乘再相加：")
print(np.vdot(a, b))
"""计算式：1*11 + 2*12 + 3*13 + 4*14 = 130"""

# 3.numpy.inner()返回两个数组的内积；对于更高的维度，它返回最后一个轴上的和的乘积
# 3.1 一维数组间的内积
print("数组内积：", np.inner(np.array([1, 2, 3]), np.array([0, 1, 0])))
# 3.2 多维数组的内积
a = np.array([[1, 2], [3, 4]])
print("数组a: \n", a)
b = np.array([[11, 12], [13, 14]])
print("数组b: \n", b)
print("a与b的数组内积：\n", np.inner(a, b))

# 4.numpy.matmul()返回两个数组的矩阵乘积
# 4.1 对于二维数组，它就是矩阵乘法
a = [[1, 0], [0, 1]]
b = [[4, 1], [2, 2]]
print("矩阵乘法：\n", np.matmul(a, b))
# 4.2 二维和一维运算
a = [[1, 0], [0, 1]]
b = [1, 2]
print(np.matmul(a, b))
print(np.matmul(b, a))
# 4.3 维度大于二的数组
a = np.arange(8).reshape((2, 2, 2))
b = np.arange(4).reshape(2, 2)
print(a)
print(b)
print(np.matmul(a, b))

# 5.numpy.linalg.det()计算输入矩阵的行列式
# 5.1 2 * 2的方阵
a = np.array([[1, 2], [3, 4]])
print("方阵的行列式：", np.linalg.det(a))
# 5.2 3 * 3的方阵
b = np.array([[6, 1, 1], [4, -2, 5], [2, 8, 7]])
print("3 * 3方阵：\n", b)
print("其行列式：", np.linalg.det(b))
# 复习行列式的定义
print(6 * (-2 * 7 - 5 * 8) - 1 * (4 * 7 - 5 * 2) + 1 * (4 * 8 - -2 * 2))

# 6.numpy.linalg.solve()给出了矩阵形式的线性方程的解
# numpy.linalg.inv() 函数计算矩阵的乘法逆矩阵。
x = np.array([[1, 2], [3, 4]])
y = np.linalg.inv(x)
print("原始矩阵x：\n", x)
print("x的逆矩阵y：\n", y)
print("x与其逆矩阵y点积：\n", np.dot(x, y))
# 6.1 现在创建一个矩阵A的逆矩阵:
a = np.array([[1, 1, 1], [0, 2, 5], [2, 5, -1]])
print('数组 a：\n', a)
ainv = np.linalg.inv(a)
print('a的逆矩阵：\n', ainv)
print('矩阵 b：')
b = np.array([[6], [-4], [27]])
print(b)
print("计算：A^(-1)B:")
x = np.linalg.solve(a, b)
print(x)
# 这就是线性方向 x = 5, y = 3, z = -2 的解
"""结果也可以使用以下函数获取："""
x = np.dot(ainv, b)
print("计算：A^(-1)B:\n", x)
```

```
dot: [[37 40]
 [85 92]]
vdot将数组展开计算内积-对应元素相乘再相加：
130
数组内积： 2
数组a: 
 [[1 2]
 [3 4]]
数组b: 
 [[11 12]
 [13 14]]
a与b的数组内积：
 [[35 41]
 [81 95]]
矩阵乘法：
 [[4 1]
 [2 2]]
[1 2]
[1 2]
[[[0 1]
  [2 3]]

 [[4 5]
  [6 7]]]
[[0 1]
 [2 3]]
[[[ 2  3]
  [ 6 11]]

 [[10 19]
  [14 27]]]
方阵的行列式： -2.0000000000000004
3 * 3方阵：
 [[ 6  1  1]
 [ 4 -2  5]
 [ 2  8  7]]
其行列式： -306.0
-306
原始矩阵x：
 [[1 2]
 [3 4]]
x的逆矩阵y：
 [[-2.   1. ]
 [ 1.5 -0.5]]
x与其逆矩阵y点积：
 [[1.00000000e+00 1.11022302e-16]
 [0.00000000e+00 1.00000000e+00]]
数组 a：
 [[ 1  1  1]
 [ 0  2  5]
 [ 2  5 -1]]
a的逆矩阵：
 [[ 1.28571429 -0.28571429 -0.14285714]
 [-0.47619048  0.14285714  0.23809524]
 [ 0.19047619  0.14285714 -0.0952381 ]]
矩阵 b：
[[ 6]
 [-4]
 [27]]
计算：A^(-1)B:
[[ 5.]
 [ 3.]
 [-2.]]
计算：A^(-1)B:
 [[ 5.]
 [ 3.]
 [-2.]]
```





