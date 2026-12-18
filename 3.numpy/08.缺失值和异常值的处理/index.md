# 缺失值和异常值处理



## 缺失值



顾名思义：数据为空，以二维数组为例，可能就是数据收据的过程中某一个样本在某个属性下的值为空：

解决方案：缺失值可以用np.nan对象表示，np.inf表示无穷大值，下面用二维数组举例：

```python
# 插入nan变量和inf变量
arr2[1,1] = np.nan # not a number
arr2[1,2] = np.inf # infinite

missing_bool = np.isnan(arr2) | np.isinf(arr2)
arr2[missing_bool] = -1
arr2
```

