# 함수자체는 존재하지만 사용되지 않음
# 함수는 호출없이 사용이 안됨
# 호출 위치는 상관이 없다 같은 프로젝트 내에 존재하면 어디서든 호출 가능
# 매개변수가 어떤게 들어가도 상관이 없다?

# def start(a,b):
#     print(a + b)

# 함수 호출
# 여러곳에서 여러번 호출 가능하다
# start(1, 5)

# 저 방식을 안따라하셔도

# def greet2():
#     name = input("당신의 이름은: ")
#     print(name)
#
# greet2()

# 함수의 종류
# 기초부분 크게 4가지
# 간단한 더하는 로직

# 1. 입력, 출력 둘다 없을떄
def a():
    num1 = int(input("숫자 1 입력: "))
    num2 = int(input("숫자 2 입력: "))
    print(f"%d 더하기 %d = %d" % (num1, num2, num1 + num2))

# a()로 호출
# a()

# 2. 입력만 존재할 떄
def b(num1, num2):
    print(f"%d 더하기 %d = %d" % (num1, num2, num1 + num2))

# b(2, 5)

# 3. 출력만 존재할 떄
def c():
    num1 = int(input("숫자 1 입력: "))
    num2 = int(input("숫자 2 입력: "))
    return num1 + num2

# 프린트 안에 함수 c 호출
# print(c())

# 4. 둘다 존재할떄
def d(num1, num2):
    return num1 + num2

# print(d(3, 3))

# 취향차이

#f포맷
# 2가지 사용법
newNum1 = 5
newNum2 = 3


# print(f"")
# f 포맷의 두번째 사용 방법
# 프로그래밍 언어
# 파이썬 = ai 데이터 수집
# 자바 = 서버만들떄
# c = 최적화가 필요한 프로그램 만들떄
# 자바스크립트 타입스크립트 = 웹사이트만들떄(js 유일)

# %d 정수형 %s 문자열

# print(newNum1,"-",newNum2, "=",  newNum1 - newNum2)
#
# print(f"%d - %s = %s" % (newNum1, newNum2, newNum1 - newNum2))
#
# print(f"{newNum1} - {newNum2} = {newNum1 - newNum2}")

sum = 0

# for문 몇번 반복할지 알고있을떄 사용하는 반복문
# for문은 초기값 조건식 증감식
# 이 3개가 존재해야 사용이 가능합니다

# 1. 초기값 (initialization)
# 반복문이 처음 시작할 때 단 한 번만 실행됨.
# 주로 반복 변수를 선언하고 초기화하는 역할을 함.

# 2. 조건식 (condition)
# 반복을 계속할지 말지 결정하는 부분.
# 조건식이 true이면 반복문 내부가 실행되고, false이면 반복문이 종료됨.

# 3. 증감식 (iteration expression)
# 한 번 반복이 끝날 때마다 실행되는 부분.
# 주로 반복 변수를 1씩 증가(i++)시키거나, 감소(i--)시키는 용도로 사용.
# for(int i = 0; i < 10; i++) {
#
# }

# 10번중 9번
# for i in range(10, 1, 1):
#     # sum += 1
#     print(i)
# print(sum)



#for문의 두번쨰 사용 방식
#언어에 따라서 자바같은경우 향상된 for문 혹은 forEach문이라부름
#js 경우 forEach라고 부름
#일반적인 for문의 사용 방식은 아니지만
# 가면갈수록 사용빈도가 늘어간다
# 서버 기준
# 서버(자바 아니면 타입스크립트(node)인데)
# 프로그래밍 중에서는 제일 쉬워요

list = ["bob", "alice", "petter"]

#리스트만큼 반복한다
#for each 루프

for i in list:
    print(i)

for i in range(0, 3):
    print(list[i])

print("첫번쨰줄", end=" ")
print("두번쨰줄")