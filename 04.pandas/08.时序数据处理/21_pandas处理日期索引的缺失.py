import matplotlib.pyplot as plt  # -*- coding: utf-8 -*-
# @Author  : 燕归巢
# @FileName: 21_pandas处理日期索引的缺失.py
# @Time    : 2023/9/15 12:25


import pandas as pd

df = pd.DataFrame(
    {
        "pdate":["2022-01-26" ,"2022-01-27" ,"2022-01-28" ,"2022-01-31"],
        "pv":[100,200,400,500],
        "uv":[10,20,40,50]
    }
)
print(df)
df.set_index("pdate").plot()
# plt.show()

# 方法一使用panda.reindex方法

# 1==》将df的索引变成日期索引

df_date = df.set_index('pdate')
print(df_date)
print(df_date.index)
df_date = df_date.set_index(pd.to_datetime(df_date.index))
print(df_date)
print(df_date.index)

# 2==》生成完整的日期序列
pdates = pd.date_range(start='2022-01-26' , end= '2022-01-31')
print(pdates)

df_date_new = df_date.reindex(pdates,fill_value=0)
print(df_date_new)


# 方法一使用panda.resample方法

# 1==》将df的索引变成日期索引
df_date = df.set_index('pdate')
print(df_date)
print(df_date.index)
df_date = df_date.set_index(pd.to_datetime(df_date.index))
print(df_date)
print(df_date.index)


# 使用DataFrame的sample的方法按照天重采样
# D ==>按照天进行采样
df_date = df_date.resample("D").mean().fillna(0)
print(df_date)



