# practice1.py
'''
    입력 함수 => input(출력할내용):입력된값
        -> 기본적으로 입력된 값을 문자열 타입 리턴
        ex) name = input("이름 입력 : ")
'''

# 1. 이름, 성별, 나이, 키 입력받아 출력
#  * 출력 형식 : 이름: xxx, 성별: xx, 나이: xx, 키: xx.xxcm
name = input("이름 : ")
gender = input("성별 : ")
age = input("나이 : ")
height = input("키 : ")

print(f"이름: {name}, 성별: {gender}, 나이: {age}, 키: {height}cm")

# 2. 두 정수 입력받아 합, 차, 곱, 몫, 나머지 계산 후 출력
n1 = int(input("첫 번째 숫자 : "))
n2 = int(input("두 번째 숫자 : "))

print(f"{n1} + {n2} = {n1+n2}")
print(f"{n1} - {n2} = {n1-n2}")
print(f"{n1} * {n2} = {n1*n2}")
print(f"{n1} // {n2} ={n1//n2}")
print(f"{n1} % {n2} = {n1%n2}")

# 3. 영어 문자열 입력받아 앞 세 글자 출력

data = input("영어 입력 : ")
print("앞 세글자 : ", data[:3])
print("앞 세글자 : ", data[0:3])

# 4. 실수 2개 입력받아 합, 차, 곱, 나누기 출력
f1 = float(input("첫 번째 실수 : "))
f2 = float(input("두 번째 실수 : "))

print(f"{f1} + {f2} = {f1+f2}")
print(f"{f1} - {f2} = {f1-f2}")
print(f"{f1} * {f2} = {f1*f2}")
print(f"{f1} / {f2} = {f1/f2}")

# 5. 두 수 입력받아 제곱과 제곱근 계산
# 각각 제곱, 제곱근
n3 = int(input("첫 번째 숫자 : "))
n4 = int(input("두 번째 숫자 : "))

print(f"{n3} 의 제곱 : {n3**2}, 제곱근 : {n3**0.5}")
print(f"{n4} 의 제곱 : {n4**2}, 제곱근 : {n4**0.5}")


# 6. 문자열 입력받아 대문자/소문자/글자 수 출력

data1 = input("문자열 입력: ")
print(f"대문자 : {data1.upper()}")
print(f"소문자 : {data1.lower()}")
print(f"글자수 : {len(data1)}")


# 7. 좋아하는 음식 3개 입력받아 리스트처럼 저장 후 출력
foods = []
food1 = input("좋아하는 음식1 : ")
food2 = input("좋아하는 음식2 : ")
food3 = input("좋아하는 음식3 : ")
foods.append(food1)
foods.append(food2)
foods.append(food3)

print("좋아하는 음식 리스트:", foods )
print("첫 번째 음식:", foods[0] )
print("마지막 음식:", foods[-1] )
foods.sort() # 기본 : 오름차순 정렬
print("오름차순 정렬 : ", foods )
# foods.reverse() # sort 후 reverse 하는 경우 내림차순 정렬
foods.sort(reverse=True) # 내림차순 정렬
print("내림차순 정렬 : ",foods )
print()

# 8. 세 개의 숫자 입력받아 합과 평균 계산 후 출력
n5 = int(input("첫 번째 숫자 : "))
n6 = int(input("두 번째 숫자 : "))
n7 = int(input("세 번째 숫자 : "))
total = n5+n6+n7
print(f"{n5}+{n6}+{n7} = {total}")
print(f"세 숫자의 평균 = {total/3}")

# 9. 문자열 입력받아 앞 3글자 + 뒤 2글자 합쳐서 출력
data2 = input("문자열 입력")
print("앞 3글자 + 뒤 2글자 = ", data2[:3]+data2[-2:])

# 10. 문자열 입력받아 대문자로 변환 후, 앞 5글자만 출력
data3 = input("문자열 입력 : ")
data4 = data3.upper()
print(data4[:5])