# 7장 :  파일 읽기
# 1. 파일 열기 | open (파일명, 모드)
fhand = open ("mbox.txt","r")

# 2. 핸들이란 : 파일 오픈 시 핸들에서 점진적으로 r 읽기 / w 쓰기 함
fhand = open ('mbox,txt','r') # 1. 핸들 얻기
text =fhand.read() # 2. 핸들로 내용 읽기
fhand.close() # 3. 다 썼으면 닫기

# 3. 개행 문자 (한 글자) : 각 줄이 끝날 때(=줄바꿈 시) 이를 알리기 위한 특수문자 \n
stuff = 'Hello\nworld!'
print (stuff)
stuff ='x\ny'
print (stuff)
print (len(stuff))
# 텍스트 파일은 일련의 줄 나열, 줄 끝에 개행 문자 \n가 있음

# 4. 시퀀스로써 파일 핸들 | 시퀀스 = 정렬된 집합
file = open ('mbox.txt')
for cheese in file :
    print (cheese)

# 5. 파일 줄 세기
fhand = open ('mbox.txt') # 파일 읽기모드로 열기 | 모드 생략 : 기본 'r' 적용
count = 0
for line in fhand : # for 문으로 각 줄 읽기
    count = count + 1 # 각 줄의 수 세기
print ('Line Count :', count ) # 줄의 수 출력

# 6. 파일 전체 읽기
fhand = open ('mbox.txt')
inp = fhand.read() # 핸들로 내용 읽기
print (len(inp)) # 읽은 내용 하나의 문자열로 읽기 (글자수세기)
print (inp[:20]) # 처음부터 ~20번 직전 (19번째)까지 글자 출력


# 7. 파일 내용 탐색 | for 문에 if 특정 조건에 만족하는 줄만 출력
fhand = open ('mbox.txt')
for line in fhand :
    if line.startswith('From:') :
        print (line)

# 8. 줄 사이 빈 줄 
# from a to b \n (줄바꿈 시 개행 문자 추가)
# \n (빈 줄, 개행 문자 추가)

# (1) 파일 내용 탐색 | 문자열 라이브러리 rstip () 오른쪽 공백 지우기

hand = open ('mbox.txt')
for line in fhand :
    line = line.rstrip()
    if line.startswith ('From:'):
        print (line)

# (2) continue 사용 
fhand = open ('mbox.txt')
for line in fhand :
    line = line.rstrip() # 한 줄씩 읽어와서 오른쪽 공백 삭제
    if not line.startswith ('From:') : # From으로 시작하지 않으면 계속 진행
        continue # continue 로 넘어가기
    print (line) # From 으로 시작하면 출력

# 9. 조건에 맞는 줄 선택하기
fhand = open('mbox.txt')
for line in fhand:
    line = line.rstrip()
    if not '@uct.ac.za' in line : # line 안에 해당 조건이 없으면 
        continue
print(line)

# 10. 파일명에 대한 프롬프트
fname = input ('Enter the file name : ')
fhand = open (fname)
count = 0
for line in fhand :
    if line.startswith('Subject : ') :
        count = count +1 
print ('Therer were',count, 'Subject lines in', fname)

# 11. 부적절한 파일명 다루기
fname = input ('Enter the file name : ')
try :
    fhand = open (fname)
except :
    print ('File cannot be opened:', fname)
    quit () # 중지, 아무 것도 반환하지 않음 
count = 0
for line in fhand :
    if line.startswith('Subject:'):
        count = count + 1
print ('There were',count, 'Subject lines in' ,fname)
print (f'Threre were {count}\n Subject lines in {fname}')