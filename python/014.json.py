#json
#javascript object notation
#프로그램끼리 데이터를 주고 받기 위한 표준 형식 -> 컴퓨터의 영어 느낌
#dict와 굉장히 비슷하지만 서로 다른 데이터 표현 형식을 갖고 있음


#json
{
    "name": "Gloria",
    "tools": ["web", "calculator"],
    "language": "English"
}

#python
{
    "name": "Gloria",
    "tools": ["web", "calculator"],
    "language": "English"
}






#json의 data type (python과 비교)

#1.json(strring) <> python(str) - 문자형

#2.json(number) <> python(int,float) -수자료형

#3. json(boolean) <> python(boolean) - 불리안(참 , 거짓)
#python - True , False (앞에 대문자)
#json - true , false (앞에 소문자)

#4.json(null) <> python(None) 

#5.json(object) <> python(dict)
#json에서 오브젝트는 {} 한쌍을 의미함
#{} 안에 내용이 있든 없든 많든 적든 항상 {} 한쌍이 오브젝트 1개
#서로 형식은 비슷해 보이지만 같은것은 아니고 서로 대응하느 관계

#6.json(array) <> python(list)
# [] <- array(값을 여러개 담을수 있는 곳)




data = {
    "name": "Gloria",
    "age": 18,
    "tools": ["web", "calculator"]
}


# Python과 JSON의 변환 
'문자열만 !!'

# Python → JSON
# json.dumps()
# Python 데이터를 JSON 문자열로 변환

# JSON → Python
# json.loads()
# JSON 문자열을 Python 데이터로 변환

# dumps()와 loads()는 파일을 다루는 것이 아니라
# json 문자열과 python의 여러 데이터들 사이의 변환을 다루는것

# 예:
# Python dict → json.dumps() → JSON 문자열
# JSON 문자열 → json.loads() → Python dict
#s를 쓰는 이유는 기본 dump , load 에다가 string만 다루기 떄문에 dump + s , load + s가 됨

# 주요 데이터 변환
# True → true
# False → false
# None → null
# dict → Object
# list → Array












#json과 python 사이의 변환
'파일 !!!!!!!'

#Python -> Json
#json.dump()
#python 형식의 데이터를 json 데이터로 바꾸어 파일에 저장함
#새로운 파일에 json 형식으로 적어야 하니까 'w'를 씀

import json
with open("txt.json","w",encoding='utf-8') as txxt :
    json.dump(data,txxt)
    #json.dump(a,b) 구조에서 b는 저장할 위치, 즉 파일이고 
    # a는 파일에 json으로 변환해서 담을 python 데이터



#Json -> Python
#json.load()
#json 데이터를 python 형식으로 바꾸어 데이터로 저장함
#기존 json 데이터를 가진 파일에서 python 형식으로 읽어와야 하니까 'r'을 씀

import json
with open('hello.json','r',encoding='utf-8') as hi :
    result=json.load(hi) 
    print(result)


#load는 json 파일 에서 데이터를 불러와서 python 데이터로 바꾸어 반환하는것까지만 . 딱. 
#dump는 load와 다르게 데이터가 주어져 있어야 하고 그 데이터를 json 형식으로 바꾸어 파일에 쓰는것까지. 반환은 안함

'''
load는 데이터를 가져와서 반환하고
dump는 미리 가져온 데이터를 변환하고 반환하지 않는것.
'''