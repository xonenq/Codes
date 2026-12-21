'''
if 기본구조

if 조건 :
    실행명령문

if 문은 무조건 제일 상위 조건부터 하나씩 체크해가며 옳은 조건 단 하나만 실행함
순서는 if , elif , else .
'''

weather=str(input("how's the weather today?"))

if weather == "rainy" :
    print("Get the umbrella")
elif weather == "sunny" :
    print("have a good day")
elif weather == "hot" :
    print("drink water")
else :
    print("i dont know")