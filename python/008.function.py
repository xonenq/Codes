'''함수 def'''

#함수의 기본 규칙 

#함수 설정
'''
def 함수 이름() :
 실행할 코드들
 ....
 ....
 ....
 ....
'''
#함수 실행
'''함수이름()'''
#def로 함수 이름을 정하고 함수를 정의.그 다음 그 함수 안에 넣을 모든 코드들을 넣음
#그리고 함수이름()을 하면 그 함수안에 있는 코드가 전부 실행됨
def location() :
 x=input("where are you?")
 print('you are ',x, 'now , so you must go turn right to get there')


#함수의 전달값과 반환값


#매개 변수 (parameter)
#함수가 값을 받을 자리 . () 안에 씀. 여러개도 가능


#전달값
#전달값은 밖에서 함수 안으로 값을 집어넣어주는것. 함수가 값을 받을수 있도록 함. 


#예시
def entrepreneur(a) :
 print(a)
entrepreneur("golden")

#여러개도 가능(지정하지 않으면 무조건 순서대로 해야함)
def entrepreneur(a,b,c) :
 print(a,b,c)
entrepreneur("elon","jeff","gorden")





'''return 뒤에 나오는 값을 , 이어서 여러개 반환하면
 그건 튜플로 저장됨.그걸 다시 어떤 변수에 저장하면, 
사용할떄는 name[index]로 불러와 사용 가능함'''

def words(a="apple",b="bear",c="coconut",d="dear") :
 return a, b, c, d 
 
inyo=words() #x라는 변수에 튜플로 저장된 words

print(inyo[0])
print(inyo[1])
print(inyo[2])
print(inyo[3])




#반환값
#반환값은 함수에서 밖으로 값을 뺴내는것. 함수 안에서 처리된 값을 밖으로 뺴냄.

#return을 통해 값을 밖으로 반환
#반환하는 순간 함수가 끝남
#예시
def add(x,y,z) :
 return x-y+z
print(add(-10,7,51))





#기본값
#함수에서 매개변수에 미리 값을 지정해줄수 있음.
#실행할때 전달값을 넣어주지 않으면 기본값으로 실행됨.

def words(a="apple",b="bear",c="coconut",d="dear") :
 return a, b, c, d 
 
print(words())







#키워드 값 
#일반적으로 매개변수에 순서대로 대응시켜야 하는것과 달리 순서 상관 없이 지정 가능
#기본값과 달리 실행할떄 값을 넣어줌

def intro(name,age,gender) :
 print(name,age,gender)

intro(age=23,name="Alex",gender="Male")








#가변인자
#매개변수에 몇개를 넣어야 할지 모르겠을떄 사용함
#기본적으로 가변인자는 def name0(*name1) : 형식으로 사용함
# *name 에서 '*'의 뜻은 변수가 몇개가 들어올지 모르니 name이라는 변수에 튜플 형식으로 저장해라 라는 뜻 

def test(*baby):
    for y in baby:
        print(y)

    total = 0
    for x in baby:
        total = total + x

    print(total)

test(1,2,3,4,5,6,7,8,9,10)



#지역 변수

'''
지역 변수는 한 함수 안에서 만들어진 변수들로 
그 변수가 정의된 함수 안에서만 작동하고 밖에선 작동하지 않음.
-> 여러 함수에서 동일한 이름의 변수를 사용 가능하다.
'''


#전역 변수
'''
전역 변수는 함수 밖에서 정의된 변수들로
함수 밖에서 정의된 변수는 함수 안 , 함수 밖 등 어디서든지 사용이 가능함.
'''


#예시

princess="Anna" #전역변수
prince="Hans" #전역변수

def kingdom(*childs) : #childs는 함수 안에서만 정의된 가변인자이자 지역변수
  print(childs)

kingdom(princess,prince)  


#추가 
#Global
#함수 안에서 전역 변수의 갚을 바꿔 쓰고 싶을떄 이용함
#기본적으로 전역변수가 하나있고 함수 안에서 global을 써서 바꿈.
num=100 #이라는 전역변수에서
def cat() :
  global num
  num=1
  return num
cat()
#이라는 함수를 쓰면 기존 전역변수는 그대로 존재하지만 그 안에 있는 값은 1로 바뀜








