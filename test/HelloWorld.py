#print("Hello World")

print( type(100) )

a = 100
print( type(a) )
a = "하이"
print( type(a))
a = [1,2,3]
print(type(a))
a[2] = 10   
print(a[-1])    # -n : 배열 끝에서부터 읽어옴
a.append(3)     # append : 리스트 끝에 데이터 추가 
a.insert(0, 10) # insert : 특정 위치에 데이터 추가
a.reverse()
print(a)
a.sort()
print(a)
f"a"            # 포멧
a = 0
print(a)
print("------------튜플-----------")
tc = (1,2,3,4,5)    # 튜플 : 리스트와 다르게 ex) tc[0] = 10 // 오류
print(tc)           #       선언 후 인덱스 항목 변경 불가
print(tc[0])
print(tc[1:])
print(tc[:1])
print('------------세트--------------')
A = {1,2,3,4,5}
B = {4,5,6,7,8}
print('A = ',A)     # 출력 시 문자열과 값 같이 출력할땐 중간에 ,(컴마) 사용
print("B = ",B)
print('A&B = ',A&B) # 교집합 : intersection / &
print('A|B = ',A|B) # 합집합 : union        / |
print('A-B = ',A-B) # 차집합 : difference   / -