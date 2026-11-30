import csv  # CSV 파일을 줄 칸으로 끊어 읽어주는 파이썬 기본 모듈
import os  # 파일 경로를 다루는 파이썬 기본 모듈

age = 36
message = "제나이는" + str(age) + "살입니다"
# age 라는 과자상자안에  숫자 36을 넣었고 숫자는
# 같이출력할수 없기에 str(문자열)형식으로 변환후
# 나이는 과 살입니다를 같이 출력할수 있게해준다
print(message)

p = float("3.14")
# 실수 float 이고 프린트를 그대로하면 출력이되고
# 타입을 쓰면 어떤형태(실수 정수인지 파악할수있음)
print(p)
print(type(p))

height = 175.5
print(type(height))
age = "20"
age2 = "30"
print(int(age) + int(age2))
# 문자열 숫자를 인트(숫자열) 로 변환후 값을 더한다
# age = 36
# print(" 저는" + str(36) + "살이에요")

# 연산자
print(10 // 5)
# 2 2개씩(몫) 5명이 나눠가짐 10개
print(10 / 5)  # 2개씩나누는것 대신 실수(소수점) 변환함
print(10 % 5)  # 10개를 5명이 나눠가지므로 남은것이없어 0
print(10 % 3)  # 1 9개씩 나눠가지면서 1개가 남음

score = 60
print(score >= 30 and score <= 20)
# 둘중 하나라도 거짓이면 False 둘다 '참' 일떄만 True
print(score >= 30 or score <= 80)
# or 둘중 하나라도 참이면 True 출력
# print(score >= 30 not score <= 80)
# ㄴ 파이썬으로는 맞지않아 and not 이들어가 둘중하나라도 아니면

# 연산자
print((2 + 3) * 5)  # 첫괄호 계산 이후 밖에 있는걸 계산한다
# 할당 연산자
cash = 3500  # 3500 숫자를 캐쉬에 저장
cash += 500  # 500이라는 숫자를 더한후 다시 담기
print(cash)  # 출력후 보여줌

holy = 17 // 5  # 예상   3묶음씩 나눠갖고 남는게 잇음
molly = 17 % 5  # 예상    2개가남음
coach = 15 % 2  # 예상 1 홀수

print(holy)
print(molly)
print(coach)
coin = 100
coin += 50
coin *= 2
print(coin)

word = "python"
print(word[::-1])

# =====================================================================
# 실습 5 — 설비별로 나눠 보고서를 만듭니다
# =====================================================================
# [문제] ① stat() 함수를 만들고 2존 온도 전체(z2)로 한 번 찍으세요
#        ② 설비(5번 열)가 "A호기", "B호기" 인 데이터로 나눠 각각 stat() 을 찍으세요
#        ③ 줄 수 검산 — A호기 줄 수 + B호기 줄 수 = 전체 가 맞는지 찍으세요.
#           설비 이름을 "A 호기" 처럼 잘못 적으면 몇 줄이 나오는지도 찍어 보세요
#        ④ 판정(7번 열)의 "양품", "불량" 으로도 나눠 건수·평균·흔들림을 찍으세요
#           (f-string 없이 출력하고, 빈 리스트면 ValueError 가 나지 않게 막으세요)

print("=" * 60)
print("[실습 5] 설비별로 나눠 비교합니다")

# 샘플 데이터: 2존 온도(z2) 120개, 측정 로그(rows) 120행
# row 구조: [순번, 1존온도, 2존온도, 라인, 상태, 설비, 주야간, 판정]
z2 = [861.40] * 54 + [860.70] * 54 + [861.12] * 6 + [856.00] * 6

rows = []
for i in range(1, 55):
    rows.append([i, 859.47, 861.40, "L1", "정상", "A호기", "주간", "양품"])
for i in range(55, 109):
    rows.append([i, 858.89, 860.70, "L1", "정상", "B호기", "야간", "양품"])
for i in range(109, 115):
    rows.append([i, 860.00, 861.12, "L1", "이상", "A호기", "주간", "불량"])
for i in range(115, 121):
    rows.append([i, 855.00, 856.00, "L1", "이상", "B호기", "야간", "불량"])


# TODO ① stat() 함수를 만들고 2존 온도 전체(z2)로 찍으세요
def stat(values):
    if not values:
        raise ValueError("stat() requires at least one value")
    m = sum(values) / len(values)
    return {
        "개수": len(values),
        "평균": round(m, 2),
        "최대": max(values),
        "최소": min(values),
        "범위": round(max(values) - min(values), 2),
        "흔들림": round(sum(abs(v - m) for v in values) / len(values), 2),
    }


# s_all = stat(z2)
# print("전체 평균", s_all["평균"], "/ 흔들림", s_all["흔들림"])

# height = 175.5
# print(type(height))
# print("20", "30")
# print(int("20") + int("30"))
# age = 36
# print("저는" + str(age) + "살이에요")
# print(f"저는 {age}살이에요")

# print(17 // 5)  # 3
# print(17 % 5)  #  2
# coin = 100
# print(coin)
# coin += 50
# print(coin)
# coin *= 2
# print(coin)

# city = "Seoul"
# print(city[0], city[-1])
# number = "010-1234-5678"
# print(number.split("-"))
# name = "경민님"
# score = "80"
# print(f"{name}의 점수는 {score}점입니다")

# age = input("나이를 입력하세요 ")
# age = int(age)
# print("내년이면", age + 1, "살이 되네요")
# age = input(int("나이를 입력하세요"))
# print()

# print("사과", "바나나", "포도")
# print("사과", "바나나", "포도", sep=",")
# print("사과", "바나나", "포도", sep="/")

# print("로딩중", end="")
# print("...", end="")
# print("완료")

# # a = int(input("첫번째 숫자:"))
# # b = int(input("두번째 숫자:"))
# # print("합은:", a + b, "입니다")
# # color = input("좋아하는색:")
# # print(f"{color}색이 예쁘네요")

# # q = int(input("첫번째 숫자: "))
# # w = int(input("두번째 숫자: "))
# # print("곱한 결과는:", q * w, "입니다")

# print("가", "나", "다", sep="-")

# age = 20
# if age >= 19:
#     print("성인입니다")

# temp = 15
# if temp >= 25:
#     print("덥네요 반팔입으세요")
# else:
#     print("쌀쌀하니 겉옷을 챙기세요")

# name = input("이름을 입력하세요:")
# print("안녕하세요, " + name + "님!")

# age = int(input("나이를 입력하세요:"))

score = 85

if score >= 90:
    print("A학점")
elif score >= 80:
    print("B학점")
elif score >= 70:
    print("C학점")
elif score >= 60:
    print("재시험")

# 복습
weight = 64.2
print(type(weight))

money = 5000
is_member = True
if money >= 3000:
    if is_member:
        print("회원가로 구매 완료!")
    else:
        print("일반가로 구매완료!")
else:
    print("잔액이 부족해요")

num = -4
if num == 0:
    print("영")
else:
    print("음수")

# age = int(input("나이를 입력하세요:"))
# if age >= 19:
#     print("입장가능")
# else:
#     print("입장 불가")

# count = int(input("점수를 입력하세요:"))
# if count >= 60:
#     print("합격")
# else:
#     print("불합격")

# num = int(input("숫자를 입력하세요:"))
# if num % 2 == 0:
#     print("짝수")
# else:
#     print("홀수")

for i in range(1, 6):
    print(i, "번째 인사: 안녕!")
for i in range(1, 10, 2):
    print(i)
fruits = ["사과", "바나나", "포도"]
for fruits in fruits:
    print("나는", fruits, "좋아해")

count = 3
while count > 0:
    print(count)
    count -= 1
print("발사")

for i in range(1, 11):
    if i == 5:
        break
    print(i)
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

for dan in range(2, 4):
    print(f"---{dan}단---")
    for i in range(1, 10):
        print(f"{dan} x {i} = {dan * i}")
total = 0
for i in range(1, 11):
    total += i
print("1부터 10까지의 합:", total)

for i in range(1, 6):
    print(f"{i}번쨰 안녕하세요")
total = 0
for i in range(2, 101, 2):
    total += i
    print(total)

for i in range(1, 20):
    if i == 7:
        break
    print(i)
a = "25"
b = 15
c = "3.5"
print(int(a) + (b))
print(float(c) + (b))
print(type(float(c)))

# 위 변수를 이용하여 다음 조건을 만족하는 코드를 작성하세요.
# 1. a를 b로 나눈 몫을 출력하세요.
# 2. a를 b로 나눈 나머지를 출력하세요.
# 3. coin에 100을 더한 후 3배로 만들고 출력하세요. (할당 연산자 사용)
# 4. a가 홀수인지 확인하여 True 또는 False를 출력하세요.

a = 23
b = 4
coin = 200

print(a // b)
print(a % b)
coin += 100
coin *= 3
print(coin)
if a % 1 == 0:
    print("True")
else:
    print("Flase")
