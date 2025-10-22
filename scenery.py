import streamlit as st
import pandas as pd
import numpy as np

st.title('🏞南宁风景探索')
st.text('探索广西南宁最受欢迎的美景！选择你感兴趣的美景，查看评分和位置。')
map_data={
    'latitude':[22.792524,22.805731,22.792011,22.813403,22.859381],
    'longitude':[108.368649,108.354040,108.323104,108.319415,108.244485],
    }

st.subheader('在南宁地图上的风景画点')
st.map(pd.DataFrame(map_data))



# 定义数据,以便创建数据框
data = {
    '月份':['01月', '02月', '03月','04月','05月','06月','07月','08月','09月','10月','11月','12月'],
    '青秀山':[2000, 1500, 1800, 1200, 2200, 2300, 2400, 2500, 2100, 1960, 1200, 1550],
    '南湖公园':[1210, 1160, 1123, 1128, 1125, 1122, 1126, 1125, 1144, 1188, 1145, 1565],
    '亭子码头':[1101, 1200, 1160, 1111, 1122, 1123, 1124, 1125, 1125, 1111, 1119, 1589],
    '三街两巷':[1212, 1113, 1515, 1562, 1485, 1245, 1586, 1584, 1574, 1563, 1581, 1954],
    '相思小镇':[1545, 1564, 4520, 1654, 1665, 1666, 1555, 1444, 1321, 1594, 1456, 1562],
    }
st.subheader('南宁风景人流量数据')
# 根据上面创建的data，创建数据框
df = pd.DataFrame(data)
# 定义数据框所用的新索引
index = pd.Series([1, 2, 3,4,5,6,7,8,9,10,11,12], name='序号')
# 将新索引应用到数据框上
df.index = index
st.table(df)
# 使用write()方法展示数据框
st.write(df)


st.subheader("景区人流量")
# 通过x指定月份所在这一列为条形图的x轴
st.bar_chart(df, x='月份')

# 修改df，用月份列作为df的索引，替换原有的索引
df.set_index('月份', inplace=True)
#折线图
st.line_chart(df)

st.subheader("景区人流量高峰时段")
# 通过width、height和use_container_width指定面积图的宽度和高度
st.area_chart(df, width=300, height=300, use_container_width=False)

data={
   "景区": ["青秀山","南湖公园","亭子码头","三街两巷","相思小镇"],
  "评分":[9.2,8.5,8.6,8.4,9.5],
}
st.subheader('南宁景区评分')
df = pd.DataFrame(data)
st.bar_chart(df, x='景区')
data={
   "景区": ["青秀山","南湖公园","亭子码头","三街两巷","相思小镇"],
   "人均消费":[20,15,45,45,16],
   }
st.subheader('南宁景区人均消费')
df = pd.DataFrame(data)
st.line_chart(df,x='景区')

def my_format_func(option):
    return f'{option}景区'

