# 6장 : string 문자열
fruit = 'banana'
letter = fruit [1]
print (letter)
x=3
w=fruit [x-1]
print (w)

# 1. len 함수 : 문자열을 입력 받아서 숫자로 출력 (문자열 길이 세기)
print (len(fruit))
y=len(fruit)
print (y)

# 2. 문자열을 통한 루프
fruit ='banana'
index=0
while index < len (fruit):
    letter = fruit [index]
    print (index, letter)
    index = index + 1

fruit ='banana'
for letter in fruit :
    print (letter)

# 3. 루프와 개수 세기
word ='banana'
count = 0
for letter in word :
    if letter == 'a' :
        count = count + 1
print (count)

# 4. 문자열 슬라이싱
s = 'Monty Python'
print (s[0:4])
print (s[6:7])
print (s[6:20])
print (s[:2])
print (s[8:])
print (s[:])

# 5. 문자열 병합
a = 'Hello'
b = a+'There'
print (b)
c = a + ' '+'There' # 연산자에 문자열 적용 = 병합
print(c)

# 6. 논리 연산자로서의 in  > True or False
fruit = 'banana'
print ('n' in fruit)
print ('m' in fruit)
print ('nan' in fruit)
if 'a' in fruit :
    print ('Found it!')

# 7. 문자열 비교
if word == 'banana':
    print ('All right, bananas.')
if word < 'banana':
    print ('Your word,'+word +', comes before banana.')
elif word > 'banana':
    print ('Your word,'+word +',comes after banana.')
else :
    print ('All right, bananas.')

# 8. 문자열 라이브러리 | lower () 소문자, upper () 대문자
greet = 'Hello Bob'
zap = greet.lower()
print (zap)
print (greet)
print ('Hi There'.lower())

stuff = 'Hello world'
print (type (stuff))
print (dir(stuff))

# 9. 문자열 탐색 | find () 함수 : 하위 문자열의 최초 등장 위치 검색
# 해당 문자열 미발견시, -1 반환
fruit ='banana'
pos = fruit.find ('na')
print (pos)
aa = fruit.find ('z')
print (aa)
# find() 함수로 탐색 시, 문자열을 소문자로 모두 바꾼 뒤 탐색하면 대소문자 관계없이 문자열 탐색 가능

# 10. 찾아서 바꾸기 = 대체 | replace () 함수 
greet = 'Hello Bob'
nstr = greet.replace('Bob','Jane')
print (nstr)
nstr=greet.replace ('o','X')
print (nstr)

# 11. 공백 제거 | strip , lstrip(), rstrip()    
greet = '    Hello Bob.  '
print (greet.lstrip())
print (greet.rstrip())
print (greet.strip())

# 공백 개수 세보기
b = 0
for x in greet :
    if x == ' ' :
        b= b + 1
print (b)

# 12. 접두사 startswith () | 특정 접두사 (앞부분)로 시작하는지 검사해 T or F 반환
# 대소문자 구분 필요
line = 'Please have a nice day'
print (line.startswith('Please'))
print (line.startswith('p'))
print (line.startswith('P'))

# 보충 startswith (prefix, start, end)
print (line.startswith('have', 7)) # have가 7번부터 시작하는지, [7:]
print (line.startswith('have',7,11)) # have가 7번부터 시작하는지, [7:11]
print (line.startswith('have',7,10)) # have가 7번부터 시작하는지, [7:10] > 문자가 잘려서 False 


# 13. 파싱과 추출
data = 'From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008'
atpos = data.find('@')
print (atpos)
sppos = data.find(' ',atpos) #두번째 인자 atpos 부터 시작해 처음으로 발견되는 ' '공백 위치 찾음
print (sppos)
host = data[atpos+1 : sppos] # 문자열 슬라이싱
print (host)