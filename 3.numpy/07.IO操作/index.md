# IO操作





- save 【保存数据】

```python
# 1.numpy.save() 函数将数组保存到以 .npy 为扩展名的文件中
a = np.array([1, 2, 3, 4, 5])
# 1.1 保存到 outfile.npy文件上
np.save('outfile.npy', a)
# 1.2 # 保存到 outfile2.npy 文件上，如果文件路径末尾没有扩展名 .npy，该扩展名会被自动加上
np.save('outfile2', a)
```



```python
n1 = np.linspace(1, 100, num=50).reshape(5, 10)
# 通过save方法保存一个ndarray
np.save('data.npy', n1)  # 第一个参数是文件名字，第二个参数是要保存的ndarray
```



```python
n2 = np.arange(100, 1000, 2).reshape(3, 5, -1)

# 通过savez方法一次性保存多个ndarray 【多个数组保存到以 npz 为扩展名的文件中】
np.savez('data2.npz', n1=n1, n2=n2)  # 按照键值对的形式传参，这样取值的时候也可以按照键来取值
```



- load 【读取数据】

```python
new1 = np.load('data.npy')
new1,new1.shape
# array..,(5,10)
```



```python
new2 = np.load('data2.npz')

new2_n1 = new2['n1']
new2_n2 = new2['n2']
new2_n1.shape,new2_n2.shape
# ((5, 10), (3, 5, 30))
```



- numpy.savetxt()以简单的文本文件格式存储数据，对应的使用 loadtxt() 函数来获取数据

```python
# 4.1 普通的
a = np.array([1, 2, 3, 4, 5])
np.savetxt('out.txt', a)
b = np.loadtxt('out.txt')
print(b)

# 4.2 使用delimiter参数
a = np.arange(0, 10, 0.5).reshape(4, -1)
print("原始数组a：\n", a)
np.savetxt("out.txt", a, fmt="%d", delimiter=",")  # 改为保存整数，以逗号分隔
b = np.loadtxt("out.txt", delimiter=",")  # load 时要指定为逗号分隔
print("b:", b)
```





## load







## loadtxt

`\ufeff` 是一个 Unicode 字符，称为 BOM（Byte Order Mark），用于指示文本文件的字节顺序。在处理文本文件时，这个字符通常出现在文件的开头，表示文件是 UTF-16 或 UTF-32 编码的。

在你的错误信息中，`'\ufeff28192.0'` 表示字符串以 BOM 开头，然后是数字 `28192.0`。这个 BOM 字符在尝试将字符串转换为浮点数时导致问题，因为 Python 的 `float()` 函数无法处理以 BOM 开头的字符串。

要解决这个问题，你可以使用以下几种方法之一：



- 方法一：去除 BOM 字符

在读取文件时，可以去除 BOM 字符。例如，使用 Python 的 `open` 函数时，可以指定编码方式：

```python
with open('your_file.txt', 'r', encoding='utf-8-sig') as file:
    content = file.read()
    # 去除 BOM 字符
    content = content.lstrip('\ufeff')
    # 然后进行其他处理
    value = float(content)
```



- 方法二：使用 `strip` 方法

在读取文件内容后，可以使用 `strip` 方法去除 BOM 字符：

```python
with open('your_file.txt', 'r', encoding='utf-8') as file:
    content = file.read()
    # 去除 BOM 字符
    content = content.strip('\ufeff')
    # 然后进行其他处理
    value = float(content)
```



- 方法三：使用 `codecs` 模块

使用 `codecs` 模块读取文件时，可以自动处理 BOM 字符：

```python
import codecs

with codecs.open('your_file.txt', 'r', encoding='utf-8-sig') as file:
    content = file.read()
    # 然后进行其他处理
    value = float(content)
```

选择一种方法去除 BOM 字符后，再尝试将字符串转换为浮点数，应该就不会再出现 `ValueError` 了。

