# 9장 : 파이썬 딕셔너리 {key:value}
# 컬렉션 : 여러 값을 하나의 변수에 할당 가능 < > 컬렉션이 아닌 것 : 변수 하나당 값 하나
# 리스트 : 순서 O, 선형 컬렉션
# 딕셔너리 : 순서 X, 고유의 라벨 O과 그에 해당하는 값이 존재

purse = dict()
purse ['money']=12
purse ['candy']=3
purse ['tissues']=75
print (purse)
print (purse['candy'])
purse['candy']=purse['candy']+2
print (purse)
print (purse['candy'])

# 리스트 
lst =list ()
lst.append(21)
lst.append(183)
print (lst)
lst[0]=23
print(lst)
'키 0 : 값 21'
'키 1 : 값 183'

# 딕셔너리 
ddd = dict()
ddd['age']=21
ddd['course']=182
print (ddd)
ddd['age']=23
print(ddd)
'키 "corse" ; 값 182'
'키 "age" : 값 21'

# 1. 딕셔너리 표현 (상수)
jjj = {'chuck':1, 'fred' :42, 'jan':100 }
print (jjj)
ooo = {} # 빈 딕셔너리 생성
print (ooo)

# 2. 딕셔녀리를 이용한 카운터 (개수 세기)
ccc = dict()
ccc['csev']=1
ccc['cwen']=1
print (ccc)
ccc['cwen']=ccc['cwen']+1
print (ccc)

# 2. (1) 딕셔너리 Traceback 에러
# 없는 key 참조시 Traceback 에러 발생
print (('csev') in ccc)

# 2. (2) 새로운 이름을 보는 경우
counts = dict()
names = ['csev','cwen','csev','zqian','cwen']
for name in names :
    if name not in counts : # 새로운 이름이 나온 경우
        counts[name]=1
    else :  # 딕셔너리 안에 있는 키(이름)가 다시 나온 경우
       counts[name] = counts[name] + 1
print (counts)

# 3. 딕셔너리의 get () 메서드
# 키가 아직 딕셔너리에 없는 경우 기본값 0으로 설정, Trackback 에러 방지
if name in counts:
    counts[name] = counts[name] + 1
else:
    counts[name] = 0 + 1

x= counts.get(name, 0)
print (x)

counts = dict ()
names=['csev','cwen','csev','zqian','cwen']
for name in names :
    counts[name]=counts.get(name,0) +1
    # counts 딕셔너리에 name 키가 존재할 경우 name에 대한 값을 불러오고,
    # 그렇지 않을 경우, counts 딕셔너리 name 키에 0이라는 값을 갖는 데이터를 추가하라는 의미이다.
print (counts)

# 4. 텍스트에서 단어 수 세기
# 4.(1) 카운팅 패턴
