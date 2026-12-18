---
Ext:
    - .zip

DatasetUsage:
    - 517483

FolderName:
    - /home/mw/input/pandas_exercise/
---

# **背景介绍**
本数据集是科赛网出品的[DATA TRAIN | 金融行业数据算法练习赛](https://www.kesci.com/apps/home/competition/59c1db9b2110010662384477)教程中对应的习题数据集，旨在通过串联一系列小数据集并附以代码分析的形式让读者对如何做数据分析进行更进一步的理解。

# **如何使用数据集**
创建项目后：    
  * Python用户，输入```ls ../input/pandas_exercise/exercise_data/```查看数据路径    
  * R用户，输入 ```list.files("../input/pandas_exercise/exercise_data/")```查看数据路径

本数据集供包含了10个文件，分别对应了[DATA TRAIN | 金融行业数据算法练习赛](https://www.kesci.com/apps/home/competition/59c1db9b2110010662384477)这篇教程中的相应练习。

# **数据描述**
|习题编号|内容|相应数据集文件|
|:---- |:-----|:------|
|练习1 - 开始了解你的数据 |探索Chipotle快餐数据|chipotle.tsv|
|练习2 - 数据过滤与排序 | 探索2012欧洲杯数据|Euro2012_stats.csv|
|练习3 - 数据分组 |探索酒类消费数据|drinks.csv|
|练习4 -```Apply```函数|探索1960 - 2014 美国犯罪数据|US_Crime_Rates_1960_2014.csv|
|练习5 - 合并|探索虚拟姓名数据|练习中手动内置的数据|
|练习6 - 统计|探索风速数据|wind.data|
|练习7 - 可视化|探索泰坦尼克灾难数据|train.csv|
|练习8 - 创建数组和数据框|探索Pokemon数据|练习中手动内置的数据|
|练习9 - 时间序列|探索Apple公司股价数据|Apple_stock.csv|
|练习10 - 删除命令 |探索Iris纸鸢花数据|iris.csv|
|奥迪二手车交易数据集|second_cars_info.csv|
|微信公众号后台数据|wechart.csv|

# **数据字典**
* **chipotle.tsv**      
chipotle快餐店的订单的样本数据 

|字段名称|解释说明|
|:---- |:-----|
|order_id|订单编号|
|quantity|数量|
|item_name|产品名称|
|choice_description|产品描述|
|item_price|产品售价|

* **Euro2012_stats.csv**  
2012年欧洲杯决赛阶段16支球队的数据

|字段名称|解释说明|
|:---- |:-----|
|Team|球队|
|Goals|进球数|
|Shots on target|射正次数|
|Shots off target|射偏次数|
|Shooting Accuracy|射门精确度|
|...|...|
更多解析请Fork**[项目页](https://www.kesci.com/apps/home/project/59e77a636d213335f38daec2)**自主学习

* **drinks.csv**    
酒类消费数据统计

|字段名称|解释说明|
|:---- |:-----|
|country|国家|
|beer_servings|啤酒消费|
|spirit_servings|烈酒消费|
|wine_servings|红酒消费|
|total_litres_of_pure_alchol|消费的纯酒精统计|
|continent|大陆|

* **US_Crime_Rates_1960_2014.csv**    
1960-2014美国犯罪率统计数据

|字段名称|解释说明|
|:---- |:-----|
|Year|年费|
|Population|人口子|
|Total|犯罪统计|
|Violent|暴力|
|Property|财产侵占|
|...|...|
更多解析请Fork**[项目页](https://www.kesci.com/apps/home/project/59e77a636d213335f38daec2)**自主学习

* **wind.data**   
1961 - 1978年爱尔兰共和国境内的**12个气象站**的风速统计,单位为knots。

|字段名称|解释说明|
|:---- |:-----|
|Yr_Mo_Dy|年月日|
|RPT|Roches Point(气象站所在城市)|
|VAL|Valentina(气象站所在城市)|
|ROS|Rosslare(气象站所在城市)|
|KIL|Killkenny(气象站所在城市)|
|...|...|
更多解析请Fork**[项目页](https://www.kesci.com/apps/home/project/59e77a636d213335f38daec2)**自主学习

* **train.csv**   
泰坦尼克号沉船旅客信息统计

|字段名称|解释说明|
|:---- |:-----|
|PassengerId|乘客ID|
|Survived|是否幸存|
|Pclass|乘客所在的舱位|
|Name|乘客姓名|
|Sex|乘客性别|
|SibSp|有多少亲属/配偶一起乘船|
|Parch|有多父母/孩子一起乘船|
|Ticket|船票号|
|Fare|费用|
|Carbin|船舱包厢号|
|Embarked|是否登船|

* **Apple_stock.csv**   
苹果公司股价信息  

|字段名称|解释说明|
|:---- |:-----|
|Date|日期|
|Open|开盘价位|
|High|当日最高|
|Low|当日最低|
|Close|收盘价位|
|Volume|成交量|
|Adj Close|经过调整的收盘价|

* **iris.csv**    
纸鸢花数据集  

|字段名称|解释说明|
|:---- |:-----|
|sepal_length|花萼长度|
|sepal_width|花萼宽度|
|petal_length|花瓣长度|
|petal_width|花瓣宽度|
|species|种类|

* **second_cars_info.csv**    
奥迪二手车交易数据集  

|字段名称|解释说明|
|:---- |:-----|
|Brand|品牌|
|Name|车型|
|Boarding_time|上牌时间|
|Km|表显里程|
|Discharge|排放标准|
|Sec_price|二手车价|
|New_price|新车价|

* **wechart.csv**    
微信公众号后台数据

|字段名称|解释说明|
|:---- |:-----|
|Date|日期|
|article_reading_cnts|阅读人数|
|article_reading_times|阅读次数|
|collect|收藏人数|


## **引用格式**
```
@misc{pandas_exercise,
    title = { DATA | TRAIN 练习题数据集 },
    author = { 小鲸 },
    howpublished = { \url{https://www.heywhale.com/mw/dataset/59e715b76d213335f38d4507} },
    year = { 2017 },
}
```