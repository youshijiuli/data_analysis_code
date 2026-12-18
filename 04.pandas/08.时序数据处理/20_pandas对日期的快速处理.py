# -*- coding: utf-8 -*-
# @Author  : 燕归巢
# @FileName: 20_pandas对日期的快速处理.py
# @Time    : 2023/9/14 18:39
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_excel("20_百度股票数据.xlsx")

print(df.head())
# 将日期的列转换为pabdas的日期


df.set_index(pd.to_datetime(df['日期']),inplace=True)
print(df)
print(df.index)
# 可以对日期进行切片的查询

# 固定筛选某一天
print(df.loc['2022-09-14'])

# 日期区间

print(df.loc["2022-09-14":"2022-08-14"].index)

# 按照月份前缀筛选

print(df.loc['2022-01'].head())


# 获取周、月、季度

print(df.index.week)

print(df.index.month)

print(df.index.quarter)

# 统计每周的开盘最高数据

print(df.groupby(df.index.week)['开盘'].max())
df.groupby(df.index.week)['开盘'].max().plot()
plt.show()

# 统计每月的开盘最高数据

print(df.groupby(df.index.month)['开盘'].max())
df.groupby(df.index.month)['开盘'].max().plot()
plt.show()

# 统计每季度的开盘最高数据

print(df.groupby(df.index.quarter)['开盘'].max())
df.groupby(df.index.quarter)['开盘'].max().plot()
plt.show()


