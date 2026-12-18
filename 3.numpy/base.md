# numpy库

## 1、创建数组

```python
import numpy as np
a = np.array([1,2,3])

b=np.array([[1,2,3],[4,5,6]])   # 创建多维数组

# print("新数组",b.reshape(3,2)) 	#改变形状

# 创建结构化数据
teacher=np.dtype([('name','S20'),('age','i1'),('salary','f4')])

# 创建结构体变量，并初始化
t1=np.array([('ycs',32,6377)],dtype=teacher)


# 利用python序列创建多维数组
l=[[1,2],[8,9]]
d=np.asarray(l)
# print(l[0][1])

# 创建区间数组
x=np.arange(1,10,1) # 初始值，终值，步长
xk=np.linspace(1,10,5) # 初始值，终值，数量

# 创建空数组
x = np.empty([3,2], dtype = int) 
# 创建与某个数组同形状的空数组
x= np.empty_like(arr)
# 创建0数组
numpy.zeros(shape, dtype = float, order = 'C')

# 创建1数组
numpy.ones(shape, dtype = None, order = 'C')

# 创建一个数组，其中每个元素都是一个数组
array_720_1 = np.zeros((720, 1), dtype=np.ndarray)
# 对每个元素进行幅值
for i in range(len(array_720_1)):
	array_720_1[i,0] = arr;

```

## 2、属性

| ndarray.ndim  | 秩，即轴的数量或维度的数量                  |
| ------------- | ------------------------------------------- |
| ndarray.shape | 数组的维度，对于矩阵，n 行 m 列             |
| ndarray.size  | 数组元素的总个数，相当于 .shape 中 n*m 的值 |
| ndarray.dtype | ndarray 对象的元素类型                      |
| ndarray.real  | ndarray元素的实部                           |
| ndarray.imag  | ndarray 元素的虚部                          |

```python
a = np.array([[1,2,3],[4,5,6]])`   

print (a.shape)
print (a.shape[0])		# 行数
print (a.shape[1])		# 列数
```

```python
b = a.reshape(3,2)   

print (b)
```

## 3、切片和索引

```python
a = np.arange(10)   

b = a[2:7:2]   # 从索引 2 开始到索引 7 停止，间隔为 2

b = a[5]

a=np.array([[1,2,3],[4,5,6]])
sur_arr = a[0:2,0:2]	# 取子数组
b = a[0] [0]
```

### 布尔索引

```python
print  ('大于 5 的元素是：') 

print (x[x >  5])
```

## 4、遍历数组

```python
#对每个数组元素访问
a = np.array([[1,1,1],[2,2,2]])
for x in np.nditer(a,op_flags=['readwrite']):    
​	print (x, end=", " )

#或者按行和列遍历
for i in a:
	for j in i:
		print(a[i][j])

```

## 5、数组操作

#### ①转置

```
print(a.T)
```

#### ②向数组添加元素

```python
print ('向数组添加元素：') 

print (np.append(a, [7,8,9]))


print ('沿轴 0 添加元素：') 	# 按行拼接
print (np.append(a, [[7,8,9]],axis = 0)) 

print ('沿轴 1 添加元素：') 	# 按列拼接
print (np.append(a, [[5,5,5],[7,8,9]],axis = 1))
```

#### 拼接数组

```python
a=np.array([[1,2,3],[4,5,6]])
b=np.array([[11,21,31],[7,8,9]])
# 可拼接多个数组
np.concatenate((a,b),axis=0)	
'''
array([[ 1,  2,  3],
       [ 4,  5,  6],
       [11, 21, 31],
       [ 7,  8,  9]])
'''
np.concatenate((a,b),axis=1)  #axis=1表示对应行的数组进行拼接
'''
array([[ 1,  2,  3, 11, 21, 31],
       [ 4,  5,  6,  7,  8,  9]])
'''
```



#### ③插入元素

```python
numpy.insert(arr, obj, values, axis)

print ('未传递 Axis 参数。 在删除之前输入数组会被展开。')
print (np.insert(a,3,[11,12]))
print ('传递了 Axis 参数。 会广播值数组来配输入数组。')
 
print ('沿轴 0 广播：')
print (np.insert(a,1,[11],axis = 0))
 
print ('沿轴 1 广播：')
print (np.insert(a,1,11,axis = 1))
```

#### ④删去元素

```python
print ('未传递 Axis 参数。 在插入之前输入数组会被展开。') 
print (np.delete(a,5)) 


print ('删除第二列：') 
print (np.delete(a,1,axis = 1)) 

```

#### ⑤**转换数据类型**

```python
# 创建一个整数类型的数组
arr_int = np.array([1, 2, 3, 4, 5])

# 将整数数组转换为浮点数类型
arr_float = arr_int.astype(float)
```

#### ⑥修改数组的元素值

```python
# 使用迭代器遍历并修改数组中的每个值
for x in np.nditer(arr, op_flags=['readwrite']):
    x[...] = x * 2
```

```python
# 创建一个与原数组相同形状的空数组
modified_arr = np.empty_like(arr)

# 使用索引遍历原数组并修改值，同时存入目标数组中
for i in range(arr.shape[0]):
    for j in range(arr.shape[1]):
        modified_arr[i, j] = arr[i, j] * 2  # 在这里进行修改操作，这里示例是将原值乘以2
```

#### ⑦增加/减少数组维度

```
t1b= np.expand_dims(arr,axis=0)
# 在axis=0增加一个维度
```

```
arr1 = arr.flatten()
# 展平为一维数组
```



## 6、Numpy数学函数

[NumPy 数学函数 | 菜鸟教程 (runoob.com)](https://www.runoob.com/numpy/numpy-mathematical-functions.html)

#### numpy.around() 

函数返回指定数字的四舍五入值。

```
numpy.around(a,decimals)
```

参数说明：

- a: 数组
- decimals: 舍入的小数位数。 默认值为0。 如果为负，整数将四舍五入到小数点左侧的位置

#### numpy.floor()

numpy.floor() 返回小于或者等于指定表达式的最大整数，即向下取整。

#### numpy.ceil()

numpy.ceil() 返回大于或者等于指定表达式的最小整数，即向上取整。

## 7、Numpy算数函数

```python
import numpy as np 

a = np.arange(9, dtype = np.float_).reshape(3,3)  
b = np.array([10,10,10])  
#两个数组相加
print (np.add(a,b))
#两个数组相减
print (np.subtract(a,b))
#两个数组相成
print (np.multiply(a,b))	# 对应元素相乘
# 矩阵相乘
C_dot = np.dot(A, B)
#两个数组相除
print (np.divide(a,b))
```

```python
numpy.reciprocal()

#返回数组逐元素的倒数。如 1/4 倒数为 4/1。
```

```python
numpy.power() 

#将第一个输入数组中的元素作为底数，计算它与第二个输入数组中相应元素的幂，例
np.power(a,2)
```

```python
numpy.mod() 

#计算输入数组中相应元素的相除后的余数
```

## 8.numpy统计函数

numpy.amin() 用于计算数组中的元素沿指定轴的最小值。

numpy.amax() 用于计算数组中的元素沿指定轴的最大值。

若不指定轴，则返回整个数组的最大或最小值

```python
a = np.array([[3,7,5],[8,4,3],[2,4,9]]) 

np.amin(a,axis = 1)  #沿一轴（横轴）的最小值，

np.amin(a,axis = 0)	 #沿0轴（纵轴）的最小值，
```

numpy.median() 函数用于计算数组 a 中元素的中位数（中值）

```python
print ('沿轴 0 调用 median() 函数：') 

print (np.median(a, axis =  0))
```

numpy.mean() 函数返回数组中元素的算术平均值

```python
print ('沿轴 0 调用 mean() 函数：')

print (np.mean(a, axis =  0))
```

numpy.average() 函数根据在另一个数组中给出的各自的权重计算数组中元素的加权平均值。

```python
a = np.array([1,2,3,4]) 

wts = np.array([4,3,2,1])

print (np.average(a,weights = wts))
```

标准差

```python
print (np.std([1,2,3,4]))
```

## 9、numpy排序，条件查找函数



#### ①numpy.sort()

numpy.sort() 函数返回输入数组的排序副本。函数格式如下：

- a: 要排序的数组

- axis: 沿着它排序数组的轴，如果没有数组会被展开，沿着最后的轴排序， axis=0 按列排序，axis=1 按行排序

- kind: 默认为'quicksort'（快速排序）

- order: 如果数组包含字段，则是要排序的字段

- ```python
	a = np.array([[3,7],[9,1]])  
	print ('按列排序：')
	print (np.sort(a, axis =  0))
	```

	

#### ②统计元素数量

```python
# 找到arr数组中等于a的元素个数
np.count_nonzero(arr==a)
```

#### ③numpy.where()

numpy.where() 函数返回输入数组中满足给定条件的元素的索引。

```python
x = np.arange(9.).reshape(3,  3)  
print ('我们的数组是：')
print (x)
print ( '大于 3 的元素的索引：')
y = np.where(x >  3) 
# 返回一个元组，左边是第一维的下标，右边是第二维的下标
(array([1, 1, 2, 2, 2]), array([1, 2, 0, 1, 2]))
# 找到所有这些值
for i in range(y[0]):
    print(x[y[0][i],y[1][i]])
```

#### ④numpy.nonzero()

numpy.nonzero() 函数返回输入数组中非零元素的索引。

```python
a = np.array([[30,40,0],[0,20,10],[50,0,60]])  
print (np.nonzero (a))
```

#### ⑤numpy.argmax() 和 numpy.argmin()

numpy.argmax() 和 numpy.argmin()函数分别沿给定轴返回最大和最小元素的索引。

## 10、使用 numpy 包生成随机数

```python
#numpy 包的 random 方法基本支持所有分布，并且能够一次生成多行多列的随机数.
#生成 [1, 10) 内的均匀分布随机数， 2 行 2 列
import numpy as np
np.random.uniform(1, 10, [2,2])

#生成 [1, 10) 内的随机整数， 2 行 2 列
np.random.randint(1, 10, [2,2])

#生成一个正态分布的随机数，均值为 5， 标准差为 1， 2 行 2 列
np.random.normal(5, 1, [2,2])

#生成一个泊松分布的随机数，均值为 5， 2 行 2 列
np.random.poisson(5, [2,2])

#生成一个指数分布的随机数，均值为 5， 2 行 2 列
np.random.exponential(5, [2,2])
```

