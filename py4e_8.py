# 8장 : 파이썬 리스트
# 1. 리스트 : n개의 변수를 하나의 컬렉션에 넣을 수 있음
# 2. 리스트와 유한 루프 
friends = ['Joseph', 'Glenn',' Sally']
for friend in friends :
    print ('Happy New Year:',friend)
print ('Done!')

# 3. 리스트의 내부
friends = ['Joseph', 'Glenn',' Sally']
print (friends[0:])
print (friends[0])

# 4. 리스트는 변경 가능 <-> 문자열은 변경 불가
lotto = [2,14,26,41,63]
print (lotto)
lotto [2] = 28 # 인덱스 연산자로 리스트 요소 변경
print (lotto)

# 5. 리스트 길이
greet = 'Hello Bob'
print (len(greet)) # 문자열 수 반환
x = [1,2,'joe',99]
print (len(x)) # 리스트 내 원소 (변수) 개수 반환

# 6. range 함수 사용하기
print (range (3))
print (list (range (3)))
friends = ['Joseph', 'Glenn',' Sally']
print (len(friends)) # 리스트 내 원소 개수 반환
print (range(len(friends))) # 원소 개수 세기 + 숫자 리스트 반환
print (list(range(len(friends)))) # 원소 개수 세기 + 숫자 리스트 반환

# 7. 두 가지 루프
friends = ['Joseph', 'Glenn','Sally']

for friend in friends:
    print ('Happy New Year :',friend)

for i in range (len (friends)) : # friends 리스트 원소 개수 세기 > 숫자 리스트 생성
    friend= friends[i] # friends 리스트에서 i에 전달된 인자
    print ('Happy New Year :',friend)

# 8. + 로 리스트 연결하기
a = [1,2,3]
b= [4,5,6]
c =a +b
print (c)
print (a)

# 9. []: 로 리스트 자르기
t = [9,41,12,3,74,15]
print (t [1:3])
print (t[:4])
print (t[3:])
print (t[:])

# 10. 리스트 메서드 = 특정 자료형에 딸려 있는 전용 함수
# x.+ ' 함수명 ' 
x = list () 
print (type(x))
print (dir(x))

print ([ m for m in dir(x) if not m.startswith ("__")])
x.append (10) # append 원소 추가하기 
x.append (3)
print (x)
x.sort () # 순서 정렬
print (x)

num1 = [1, 2,3, 4]
num2 = [6, 7, 8, 9]
num1. append (num2)
print (len(num1))
print (num1) # [1,2,3,4,[6,7,8,9]]

# 11. 리스트 만들기
stuff = list ()
stuff.append ('book')
stuff.append (99)
print (stuff)
stuff.append ('cookie') # 새 원소는 리스트 끝에 더해짐
print (stuff)

# 12. 논리 연산자 in, not in 
# 리스트 원소 탐색 # | 특정 원소가 리스트에 있는지 탐색 
some = [1,9,21,10,16]
print (9 in some )
print (15 in some )
print (20 not in some)

# 13. 리스트 순서 및 정렬| 원소 간 순서 변경
friends = ['Joseph', 'Glenn',' Sally']
friends.sort () # sort 메서드 : 스스로 정렬
print (friends)
print (friends[1])

# 14. 내장 함수와 리스트
nums = [3, 41,12, 9,74, 15]
print (len(nums))
print (max(nums))
print (min(nums))
print (sum(nums))
print (sum(nums)/len(nums)) # 리스트 내 평균 값

total = 0
count = 0
while True :
    inp = input ('Enter a number : ')
    if inp == 'done' : 
        break
    try :
        value = float (inp)
        total = total + value 
        count = count  + 1
    except :
        print ('Error')
    
average = total / count 
print (f'Average : {average}')

numlist = list ()
while True :
    inp = input ('Enter a number : ')
    if inp == 'done' : 
        break
    value = float (inp)
    numlist.append (value)

average = sum (numlist)/len (numlist)
print ('Average : ', average)

# 15. 문자열과 리스트
abc  = 'With three words'
stuff = abc.split() 
# split() 함수 : 문자열을 나누고 문자열로 구성된 리스트를 생성
print(stuff)
print (len(stuff))
print(stuff[0])

line = 'A lot     of spaces' # 구획 문자 미지정시, 공백도 구획문자로 여겨짐
etc = line.split()
print (etc)
line ='first;second;third'
thing = line.split() # 구획 문자 미지정, 공백을 구획 문자로 인식 > 공백 단위로 나눈다는 뜻이 됨
print (thing) # 하나로 문자열로 인식
print (len(thing))

thing = line.split(';') # 구획 문자 지정 ';'
print (thing) # ';'를 기준으로 문자열을 쪼갬
print(len(thing)) # 인자 3개로 인식

line = 'From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008'
words = line.split () # 공백 단위로 나눈다는 뜻이 됨
print (words)

# 16. 이중으로 나누는 패턴 : 하나의 구획 문자로 나누고 다시 다른 구획 문자로 나눔
line = 'From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008'
words = line.split ()
email = words[1]
print (email)
pieces =email.split('@')
print (pieces)
print(len(pieces))
print (pieces[1])
