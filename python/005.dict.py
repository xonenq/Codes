""" 
딕셔너리 

딕셔너리의 기본 구조는 
{key : value} 이렇게 이루어짐
하나의 키에는 하나의 값만 정의될수 있음.

숫자 자료형은 그냥
문자 자료형은 "" 붙여야 함

"""

fruits = {
    1: "사과",
    2: "바나나",
    3: "딸기",
    4: "포도",
    5: "오렌지"
}

dictionary = { 
    "one": "사과",
    "two": "바나나",
    "three": "딸기",
    "four": "포도",
    "five": "오렌지"
}

#딕셔너리 이름[key 값] 구조를 기본 적으로 가짐


#출력 방법 2가지
print(fruits[3])
print(dictionary["one"]) 

print(fruits.get(3))

#key 값이 없는 경우
'dictionary[] 구조는 실행을 멈춤'

'dictionary.get() 구조는 None 반환 + 뒤에 있는 코드 계속 실행'
'print(dictionary.get(),"") 형식에서 먼저 해당하는 key 값이 있으면 뒤에 새롭게 할당하는 ""는 무효 처리 됨'


#key 값이 딕셔너리에 존재하는지 확인
'key in dictionary' #구조를 사용
'있으면 True , 없으면 False'

print(3 in fruits)
print(6 in fruits)

#기존 딕셔너리에 새로운 세트 추가하기
'dictionary[key]=value'

fruits[6]="blueberry"
print(fruits[6])


#기존 딕셔너리에서 키 삭제하기
'del dictionary[key]'

del fruits[1]
print(fruits)

#key 들만 출력
print(dictionary.keys())

#value 들만 출력
print(dictionary.values())

#key & value 출력
#그냥 딕셔너리를 출력하면 딕셔너리 그 자체를 출력
#itmes를 쓰면 key&value가 한쌍식 나옴
print(dictionary.items())

 #모든 딕셔너리 값들 지우기
dictionary.clear()


#딕셔너리 안의 딕셔너리
'''
기존 구조에 key : value 에서
value에 새로운 딕셔너리를 넣을수도 있음.
'''

people = {
    "person1":{"name":"steve","age":20},
          "person2":{"name":"alex","age":21}
          }

'''
원하는걸 뽑고 싶을 떄는 기존 방식을 이어 붙이면 됨
!만약에 person2의 나이를 알고 싶다 -> print(people["person2"]["age"])
이런식으로
'''
print(people["person2"]["age"])


#리스트 안의 딕셔너리
'''
말그대로 리스트 안의 인덱스가 딕셔너리 자료형으로 이루어져 있음
'''

people = [
    {"name": "steve", "age": 20},
    {"name": "alex", "age": 21}
         ]

''' 
원하는걸 뽑고 싶을 떄는 기존 방식을 이어 붙이면 됨
!만약에 첫번째 사람의 이름을 알고 싶다 -> print(people[0]["name"])
'''  
