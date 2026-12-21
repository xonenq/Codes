'''문자열'''
#문자열이란? 문자들의 나열
string="The Rome empire was the best"

#문자열 슬라이싱
print(string[0]) #[인에 있는 위치의 인덱스 출력]
print(string[0:1]) #[?:?] ?~? 범위 만큼의 인덱스 출력
'''문자열을 읽을때 0부터 시작해 n까지 감 [0:n]
   [:n] -> 처음부터 n 직전까지
   [n:] -> n부터 맨 끝까지
   
   + 뒤에서부터 읽을 때는 맨 뒷글자가 -1부터 시작!
   [-n:] -> 뒤에서 n번째 글자부터 맨 끝까지 다 가져오기
   [-10:-2] -> 뒤에서 10번째부터 뒤에서 3번째(-2 직전)까지 가져오기
   
   -> 결론: 원하는 부분만 쏙 오려낼 때는 [시작인덱스 : 끝인덱스직전] 이렇게! '''



#문자열 처리 함수
inta="python is amazing"

print(len(inta)) #len -> 문자열 길이(글자 수)를 알려줌 int 임

print(inta.upper()) #전부 대문자로 변환
print(inta.lower()) #전부 소문자로 변환

print(inta.strip()) #전체 문자열의 맨 앞 맨 뒤 공백 제거

print(inta.replace("?","?")) #문자열에서 첫번쨰 물음표 인덱스를 2반째 ?로 교체

print(inta.split("p")) #split()안에 들어오는 문자 기준으로 나눔. 아무것도 안쓰면 공백 기준
 
print("python" in inta) #특정 문자가 문자열 안에 있는지 확인
print("apple" in inta) #있으면 True. 없으면 False

print(inta.index("n")) #""안의 문자가 몇번째에 있는지 알려줌
#문자가 없으면 실행이 끝남

print(inta.find("n")) #문자열에서 찾는 문자나 문자열이 몇번쨰 인덱스에서 시작하는지 알려줌. 만약 찾는 문자가 없다면 -1을 반환함
#문자가 없어도 -1을 반환하고 실행을 계속 이어감

print(inta.count("n")) #문자열에서 원하는 문자가 몇번 나왔는지 카운트

#이것들을 이어 붙이고 싶으면 .lower().upper.().strip.?() 이런식으로 . 으로 이어나가면 됨

# .은 앞의 변수/값에서 . 뒤에 있는 기능을 선택해서 접근하는 것
# ()는 그 기능을 실제로 실행하는 것
# () 안의 내용은 그 기능에 따라 필요한 값을 넣는 것




'''문자열 포맷 방법'''
#문자열 포맷 방법 1

print("i am %d age old" %20) # #d에 #? 값을 넣어줌.

print("i like the %s"%"brawl stars") # #s깂에 #?을 넣어줌.
 
print("i love the man who do %c" %"k") #c값에 #?를 넣어줌.

print("i love %s and %s and %s and %s" % ("apple","banana","kiwi","lemon")) #여러개를 입력할때는 괄호치고 ""안에 순서대로 넣어줌


''' 
%d는 정수 값만 가능함
%c는 오직 한 글자만 가능함
%s는 여러글자, 숫자 전부 다 가능함
'''


#문자열 포맷 방법 2
print("i love {} the most" .format(20))

print("i love {} and {} the most" .format("dragon","phoenix"))
#만약 {} 안에 숫자를 넣으면 0~n까지 그 위치에 괄호안의 문자가 차례대로 들어감
#인덱스 번호를 불러옴
#print("i love {0} and {0} the most" .format("dragon","phoenix")) -> 


#문자열 포맷 방법 3
print("i love the {man} most in the world and my age is {age}, " .format(man="father",age=30))
#.format뒤 괄호에 변수 형태로 적고 {}에 변수 이름을 적으면 문자열 포맷 가능
#먼저 변수에 저장해놓고 나중에 변수.format()으로 불러와도 작동함


#문자열 포맷 방법 4
#변수를 먼저 만들어주고 f''형태로 문장을 적으면 똑같이 포맷 가능 <<-- 이게 goat아님?
man="Donald Trump"
age=18
print(f"i love the {man} most in the world and my age is {age}")





#탈출 문자

#문장에서 줄을 바꿀때는 \n 을 사용한다.
print("The Rome Empire Was One Of The Best Countries Ever")
print("The \nRome Empire Was One\nOf The Best Countries Ever")

#문자열 안에서 "" 쓰는법
#각각의 " 앞에 \를 붙인다
print("The Rome \"Empire\" Was One Of The Best Countries Ever")

#문자열 안에서 \ 쓰는법
#\\ 식으로 쓰면 \ 한개로 인식한다
print("The Rome \\Empire \\Was //One //Of The Best Countries Ever")

# \r : 커서를 맨 앞으로 이동함
# \r 바로 뒤에 나오는 문자열을 맨 앞에서 부터 교체함
#여기서는 godzila 일곱 글자를 앞에서 부터 차례대로 i am th 7글자를 교체함. 그래서 godzilae가 출력됨
print("I am the \rgodzila")

# \b : 바로 앞의 한 글자를 삭제
# 이건 고전 문법이라 잘 안씀
print("Redd\bApple")
"""RedApple"""

# \t : 키보드의 tab과 같은 역할
# vsCode에서는 기본 적인 칸이 4칸임. 
#그래서 아래 1~3글자 + \t 하면 
print("iam\tthebestguy")