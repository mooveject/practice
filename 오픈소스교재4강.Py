# 4.1.4 데이터 전처리 과정
# 데이터 축소 - 군집화 , 샘플링 기법
# 데이터 축소 기법 사용 예

import pandas as pd 
from sklearn.cluster import KMeans
data = {'age' :[25,30,22,35,40],
        'income' : [3000,4000,2800, 5000, 6000]}

df = pd.DataFrame(data)
Kmeans = KMeans(n_clusters = 3, random_state =42)
df ['cluster']=Kmeans.fit_predict(df[['age','income']])

print (df)

# 4.2.2 데이터 훑어보기
# describe() 메서드 기본 활용
import pandas as pd
import numpy as np

data = { 
    'name' : ['Jina', 'Tom', 'Alex'],
    'age' : [25, 30, 25],
    'country' : ['Korea','USA','France'],
    'hobby' : ['reading','Game','football']
}

df = pd.DataFrame(data)

print ('1.기본 describe():')
print (df.describe())

print ('\n2. 모든 데이터 타입 :')
print (df.describe(include='all'))
# include = 'all' 옵션  = 모든 데이터 타입 포함 
print ('\n3.수치형 데이터만 :')
print (df.describe(include=[np.number]))
# inclue = [np.number] = 수치형 데이터만
print ('\n4.범주형 데이터만 : ')
print (df.describe(include=['object']))
# include = ['object']는 범주형 데이터만
print ('\n5. age 열 분석 :')
print (df['age'].describe())
# 특정 열을 선택하여 분석 > df['열이름'].describe()

# 4.2.3 DataFrame 열 선택 및 조작
import pandas as pd

data = {
    'name' : ['Jina', 'Tom', 'Alex'],
    'age' : [25, 30, 25],
    'country' : ['Korea','USA','France'],
    'hobby' : ['reading','Game','football'],
    'sleep_time' : [11,12,10]
}

df = pd.DataFrame (data)
selected_cols = df [['name', 'age', 'sleep_time']]
print ('\n2. 특정 열만 선택해서 제공 :')
print (selected_cols)

reordered_cols = df [['country','sleep_time','hobby','name','age']]
print ('\n3. 열 순서 변경 : ')
print (reordered_cols)

df_renamed = df.rename (columns={'name':'이름', 'age':'나이', 
                                 'hobby':'취미', 'sleep_time':'취침시간','country':'국가'})
print ('\n 4. 열 이름 변경 :')
print (df_renamed)

# 4.2.4 DataFrame 행 선택 및 정렬
# 행 선택 및 정렬
df = pd.DataFrame(data, index=data['name'])
# loc 인덱서 : 인덱스 값으로 범위 선택
print (df.loc['Jina'])
print (df.loc ['Tom':'Alex'])
# iloc 인덱서 : 정수(위치) 기반 
print (df.iloc[1])
print (df.iloc[0:2])

# 조건식 활용 데이터 필터링 
print (df[df['age']>=26]) # 나이 속성에 대한 조건으로 필터링
print (df[df['sleep_time']==10]) # 취침시간 속성에 대한 조건으로 필터링
print (df[(df['age']==25)&(df['sleep_time']<12)]) 
# 논리 연산자 & > 복합 조건 True 출력 

# DataFrame 데이터 정렬
df_indexed =pd.DataFrame(df_renamed).set_index('이름')

print (df.sort_values(by='나이'))
print (df.sort_values(by='나이', ascending = False))
print (df.sort_values(by =['나이', '취침시간'],ascending=[True,False]))

print (df_indexed.sort_index())
print (df_indexed.sort_index(ascending=False))

