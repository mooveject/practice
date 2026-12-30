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
counts = dict () # counts 라는 딕셔너리 생성 
print ('Enter a line of text')
line = input ('') # 문장을 입력 받음
words = line.split() # 문자열을 구획 문자 기준에 맞춰 쪼갬 > words 리스트 생성
print ('Words:',words)
print ('Counting...')
for word in words : 
    counts[word]=counts.get(word,0)+1 # words 리스트에서 가져온 변수를 하나씩 dictionary 에 할당 + get() 메소드롤 기본값 0 부여, Traceback 방지
print ('Counts', counts)

# 5. 유한 루프와 딕셔너리
counts = {'chuck' : 1, 'fred': 42, 'jan':100 }
# for문으로 딕셔너리 모든 원소 순회 가능. 모든 키를 거치며 값을 찾음
for key in counts :
    print (key, counts[key])

# 6. 키와 값 목록 검색 > 출력
jjj = {'chuck' : 1, 'fred': 42, 'jan':100 }
print (list(jjj))
print (jjj.keys())
print (jjj.values())
print (jjj.items()) # 튜플 형태로 출력 

# 7. 두 개의 반복 변수
for aaa, bbb in jjj.items() :
    print (aaa, bbb)
# 2개의 반복 변수로 키 - 값 쌍을 반복해서 다룸
# 첫번째 변수는 key, 두번째 변수는 value에 대응

(1)
name = input ('Enter file:')
handle = open (name)

counts = dict()
for line in handle :
    words = line.split()
    for word in words :
        counts[word]=counts.get(word,0)+1
(2)
bigcount = None
bigword = None
for word, count in counts.items():
    if bigcount is None or count > bigcount:
        bigword = word
        bigcount = count
print (bigword, bigcount)

