#list 
#리스트란? 
#차례가 있는 목록표이다. 인덱스는 항상 0부터 시작함
#추가로 리스트 안에 리스트를 넣을수도 있음


#리스트의 기본 구조
list=[1,2,3,4,5,6,7,8,9,10]
new_list=[3,6,5,1,9,2,8,7,4]
print(list)

#리스트에서 []
'''리스트에서 [] 사이에 숫자를 넣으면 그 값에 해당하는 인덱스를 불러옴'''

#리스트에서 원하는 요소가 몇번째에 있는지 뽑기
print(list.index(4))


#list에 인덱스 추가하기 -> append는 항상 리스트 맨 뒤에 추가됨
list.append("great question")
print(list) 

#리스트에서 원하는 위치에 엘리먼트 추가하기(한번에 하나만)
#list.insert(원하는 위치 , 원하는 엘리먼트)
list.insert(2,2.2)
print(list)

#+원하는 위치에 여러개의 요소를 끼워 넣기
#list[?:?](원하는 구간)=[리스트 요소들]
list[1:1]=("goat","love","freak")

#원하는 요소를 리스트에서 추출 + 삭제,반환c
#list.pop() -> 괄호 안에 숫자는 그 위치의 인덱스를 추출, 반환
#리스트에서 말그대로 
print(list.pop())

#리스트에서 원하는 엘리먼트가 몇번 있는지 확인
#list.count(원하는 요소)
list.append(1)
print(list.count(1))

#리스트의 정렬
#list.sort() -> 작은것 부터 정렬함
#list.sort(reverse=True) -> 큰 것부터 정렬함
'''기존 리스트를 수정하고 수정된 리스트가 최종 리스트임'''
new_list.sort()
print(new_list)

#리스트 순서 뒤집기
#list.reverse -> 순서를 완전히 뒤바꿈
'''기존 리스트를 수정하고 수정된 리스트가 최종 리스트임'''
list.reverse()
print(list)

#리스트를 비우기
#list.clear()
list.clear()
print(list)

#리스트 확장(합치기)
#list.extend(원하는 리스트 이름)
'''기존 리스트를 수정하고 수정된 리스트가 최종 리스트임'''
flowers = ["rose", "tulip", "lily", "daisy", "lavender"]
breads = ["baguette","ciabatta", "rye", "brioche", "naan"]
flowers.extend(breads)
print(flowers)