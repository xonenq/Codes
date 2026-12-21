#exception 
#오류가 발생하는 상황
#기본 원칙 : 원하는 상황에 원하는 오류만 잡아내서 그 상황에 어떻게 대응할지 프로토콜을 만들어 놓는것


#예를들어 이런 경우 문자를 입력하면 코드가 실행을 멈춰버리고 다음 코드르 실행을 못함
x=int(input("enter the numberen"))
print(x)


#exception handling
#예외가 발생 했을때 예외를 다루는 개념
#"문제가 발생할 수도 있다는 것을 전제로 하고, 발생했을 때 어떻게 대응할지 정해놓는다."


#try/except
'''
기본 구조
try :
 실행할 코드
except :
 실행할 코드
 '''

# try
#  ↓
# 코드 실행
#  ↓
# 예외 발생?
#  ├─ 아니오 → 그대로 다음 코드로
#  │
#  └─ 예 → try 중단
#           ↓
#         except 실행

#try는 들여쓰기한 코드를 한번 시도해보겠다
#except는 시도했는데 오류가 발생했을때만 들여쓰기한 코드를 실행할게 -> try로 돌아가지 않고 다음 코드 실행


#except에서 원하는 오류만 예외로 지정해서 넣을수 있음
#예외에는 여러 종류가 있어서 원하는 예외 상황만 골라서 처리 가능
'''예상할 수 있는 예외는 구체적으로 처리하고, 정말 예상하지 못한 예외는 상황에 따라 별도로 처리한다.'''


try :
    print("")
except : #는 기본적으로 모든 오류를 잡음
    print("")


try :
    print("")
except ValueError : #원하는 에러만 잡음. 그중 valueerror
    print("Doomed")
except FileNotFoundError : #여러개도 가능. 에러 마다 다른 대응 만들기 가능
    print("Doomed 2")

except Exception : #앞에서 잡지 못한 에러들을 잡아줌. 근데 프로그래밍 버그까지 다 잡기 떄문에 최종적으로 알잘딱 해서 쓰기   
    print("")







#as ?
#예외 상황을 as 뒤에 변수에 담는 것
try :
    x=int(input("hello? enther one number"))
except ValueError as name :
    print(name)

#여기서는 ValueError가 났을시에 name이라는 변수에 그 예외 객체을 담음
#예외 객체 = 발생한 예외 상황에 대한 정보를 갖고 있는 값
#그리고 그 변수를 print 하면 어떤 오류가 났는지 구체적으로 알려줌 (구체적 오류 내용) -> 유용

#숫자 대신 hello를 입력한 상황    ->      invalid literal for int() with base 10: 'hello'





# 숫자가 아닌 것을 입력하면 ValueError를 처리하고
# → "숫자를 입력해주세요." 출력
# 숫자를 입력했는데 0보다 작으면 raise ValueError로 직접 예외 발생
# → "나이는 음수일 수 없습니다." 출력
# 정상적인 숫자를 입력하면 else에서
# → "정상적인 나이입니다." 출력
# finally에서는 항상
# → "입력 처리가 끝났습니다." 출력
# as e를 사용해서 예외 메시지를 출력할 것
# 힌트 없이 네가 직접 짜봐.
# try / except / as / else / finally / raise를 전부 사용해야 해.









#else
#try에서 코드가 성공했을때의 상황을 가짐
#기본적으로 코드가 성공했을때는 try를 벗어나 다음 코드로 가지만 
# else를 지정해주면 else를 실행후 다음 코드로 넘어감
try : 
    age=int(input("your age? :"))
except :
    print("enter with number, man")
else : #!!  
    print("thanks!") #!!








#finally
#try에서 예외 발생 여부와 상관없이 넘어가기전 무조건 실행되는 구문
# 왜 필요한가?
# 어떤 상황에서도 반드시 실행해야 하는 정리 작업에 사용함.


try : 
    age=int(input("your age? :"))
except :
    print("enter with number, man")
else : #!!  
    print("thanks!") #!!
finally :
    print('whatever you wrote, you are fool and dumb! wwwww😭')









#raise
#에러를 직접 발생시킴
#프로그램이 지정한 규칙을 어겼을때 일부러 에러를 일으켜서 에러에 대한 상황에 대처할수 있도록 함
#즉, 단순한 조건 판단에는 if/else가 충분하고, "이 상황을 프로그램의 오류 흐름으로 전달해야 한다"면 raise를 사용하는 것이라고 이해.

#예를 들어 2000년생 이상이면 가입을 못함

try :
    by=int(input("whay year were you born in?"))

    if by >= 2000 :
        print("OLD !")
        raise ValueError
except ValueError("Sorry, we hope you are younger!") : #이런식으로 지정한 에러값 뒤에 원하는 오류 메세지를 넣을수도 잇음
    print("who born before 2000 can't join us.. sorry")
