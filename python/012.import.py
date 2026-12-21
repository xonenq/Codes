'''
객체
 │
 ├── 속성     → object.name
 │              "가지고 있는 정보 가져오기"
 │
 └── 메서드   → object.speak()
                "가지고 있는 기능 실행하기"
'''


#module : 모듈
#모듈이란 여러가지의 비슷한 기능들을 하나로 묶어놓은 코드 단위

#import
#import란 원하는 모듈을 불러오는 명령어 
# -> 모듈을 가져오면 그 안에 있는 기능들을 사용할수 있음 

#예를 들어 math라는 모듈을 가져오고 싶을때
import math

#이 모듈의 기능을 사용하고 싶을떄 
#모듈이름.기능()

#예시
import random
print(random.randint(1,100))

'-----------------------------------------------------------'

#모듈을 다른 방식으로 가져오는 법
#from "module name" import "funiton"


#모듈을 이렇게 가져올시 필요한 기능만 딱 골라서 가져올수 있음

#예시 1
from random import randint

#예시 2 - 여러개도 가능
from math import sqrt,radians,sin



'-----------------------------------------------------------'

#별명 붙이기
#as 뒤에 나온 이름으로 가져온 모듈을 선언할수 있음
#이름을 짧게 하거나 겹치는 것을 피하기 위해 사용

#import "module name" as "new name"
#from "module name" import "function" as "new name"

#예시
import math as loov
print(loov.sqrt(16))


'-----------------------------------------------------------'
#모듈 종류

#대표적인 것들
import math #수학
import random #랜덤
import datetime #날짜와 시간
import os #운영체제
import pathlib #파일 경로
import json #json 형식
import re #문자열에서 특정 패턴을 찾거나 처리할때 사용
import subprocess #외부 프로그램/명령 실행
import logging #프로그램 작동중 일어난 일들을 기록


'-----------------------------------------------------------'
#datetime
#datetime은 날짜와 시간을 다루는 python 표준 라이브러리
'''
dt.datetime.now()처럼 여러 단계가 .으로 연결될 수 있다.
 각각 무엇을 가리키는지는 사용하는 라이브러리와 객체에 따라 다르므로 
 실제 구조를 확인하면서 익힌다.
 ()는 함수/메서드를 호출(실행)할 때 사용한다.
'''

import datetime as dt #basic


'----------------------------------------------------'
#현재 날짜와 시간 
jog1=dt.datetime.now()#-> 년,월,일,시,분,초 표시

print(jog1)
'----------------------------------------------------'
#날짜만 가져오기
jog2=dt.date.today()#-> 년,월,일 표시

print(jog2)
'----------------------------------------------------'
#날짜에서 원하는 것만 가져오기 (년,월,일)
jog3=dt.datetime.now()

jog3_1=jog3.year #년
jog3_2=jog3.month #월
jog3_3=jog3.day #일
'----------------------------------------------------'
#시간만 가져오기
jog4=dt.datetime.now()

jog4_1=jog4.hour #시간
jog4_2=jog4.minute #분
jog4_3=jog4.second #초


'-----------------------------------------------------------'
#pip / external library

#표준 라이브러리
#파이썬에 내장되있는 라이브러리로 math,random 등이 있음

#외부 라이브러리
#파이썬에 내장 되있지 않아 따로 설치해야 하는 라이브러리로 requests,ollama 등이 있음

#pip
#python3에 패키지를 설치하고 관리하는 도구
#예를 들어 pip install request 로 request 패키지를 설치 가능함

#pip / import 차이
#pip는 python 패키지를 설치하는것
#import는 설치한 패키지를 불러오는것


'-----------------------------------------------------------'
