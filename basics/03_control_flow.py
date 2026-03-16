# ============================================
# 📘 03. 조건문과 반복문 (Control Flow)
# ============================================
#
# 🔑 핵심 개념:
#   파이썬과 Java의 가장 큰 문법 차이는 바로 "들여쓰기"입니다.
#
#   Java는 중괄호 {}로 코드 블록을 구분하지만,
#   파이썬은 들여쓰기(indent)로 블록을 구분합니다.
#   들여쓰기가 코드의 구조를 결정하므로, 반드시 일관되게 사용해야 합니다.
#
#   관례: 공백 4칸 (탭 아님! IDE에서 자동 설정됨)
#
#   Java:                          Python:
#   if (x > 0) {                   if x > 0:
#       System.out.println(x);         print(x)
#   }
#
# ⚠️ 흔한 실수:
#   - 콜론(:) 빠뜨리기: if x > 0 ← 에러! (if x > 0: 가 맞음)
#   - 들여쓰기 불일치: IndentationError 발생
#   - 조건문에 괄호 넣기: if (x > 0): ← 동작은 하지만 파이써닉하지 않음

# ----------------------------------------
# 1. 조건문 (if / elif / else)
# ----------------------------------------
# Java: if / else if / else
# Python: if / elif / else
#
# 차이점:
#   - 조건식에 괄호 불필요 (써도 되지만 안 쓰는 게 관례)
#   - else if → elif (줄여서!)
#   - 중괄호 대신 콜론(:)과 들여쓰기
#   - switch문 → match-case (Python 3.10+)
print("=== 조건문 ===")

score = 85

# Java:                              Python:
# if (score >= 90) {                  if score >= 90:
#     grade = "A";                        grade = "A"
# } else if (score >= 80) {           elif score >= 80:
#     grade = "B";                        grade = "B"
# } else {                            else:
#     grade = "F";                        grade = "F"
# }                                   (끝!)

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"점수: {score}, 학점: {grade}")

# 📌 논리 연산자
# Java: && || !
# Python: and or not (영어 단어 사용!)
age = 25
has_license = True

if age >= 18 and has_license:
    print("운전 가능!")

if not has_license:
    print("면허가 없습니다")

# 📌 삼항 연산자 (Ternary / Conditional Expression)
# Java:   String result = (age >= 18) ? "성인" : "미성년";
# Python: result = "성인" if age >= 18 else "미성년"
#
# 읽는 순서: "성인을 반환해, 만약 age >= 18이면, 아니면 미성년을"
age = 20
result = "성인" if age >= 18 else "미성년"
print(f"나이: {age} → {result}")

# 📌 Truthy / Falsy — 파이썬만의 중요한 개념!
# Java에서는 if문에 반드시 boolean이 와야 하지만,
# 파이썬에서는 어떤 값이든 True/False로 평가됩니다.
#
# Falsy (False로 평가되는 값들):
#   None, False, 0, 0.0, "", [], (), {}, set()
#   → "비어있거나 없는 것"은 전부 False!
#
# Truthy (True로 평가되는 값들):
#   위의 Falsy 값들을 제외한 모든 것
#   → 1, -1, "hello", [1,2], {"a": 1} 등
#
# 💡 실전에서 자주 쓰는 패턴:
my_list = []
if my_list:                              # len(my_list) > 0 대신 이렇게!
    print("리스트에 데이터 있음")
else:
    print("리스트가 비어있음")            # 이게 출력됨

username = "홍길동"
if username:                              # username != "" and username is not None 대신!
    print(f"이름: {username}")

# 📌 is vs == 의 차이
# == : 값이 같은지 비교 (Java의 .equals())
# is : 같은 객체인지 비교 (Java의 ==)
# None 비교 시에는 is를 사용하는 것이 관례!
value = None
if value is None:                        # ✅ 올바른 방법
    print("값이 없습니다")
# if value == None:                      # ⚠️ 동작은 하지만 권장하지 않음


# ----------------------------------------
# 2. for 반복문
# ----------------------------------------
# 파이썬의 for문은 Java의 향상된 for문(for-each)과 비슷합니다.
# "컬렉션의 각 요소를 하나씩 꺼내서 처리"하는 구조입니다.
#
# Java의 전통적인 for(int i=0; i<n; i++) 스타일은
# 파이썬에서 range()를 사용해 구현합니다.
print("\n=== for 반복문 ===")

# 📌 range() — 숫자 시퀀스 생성기
# range(끝)          → 0부터 끝-1까지
# range(시작, 끝)     → 시작부터 끝-1까지
# range(시작, 끝, 간격) → 시작부터 끝-1까지, 간격만큼 건너뜀
#
# ⚠️ 끝 숫자는 포함되지 않습니다! (슬라이싱과 동일한 규칙)

# Java: for (int i = 0; i < 5; i++)
for i in range(5):  # 0, 1, 2, 3, 4
    print(f"  i = {i}")

print("짝수:")
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8 (시작=0, 끝=10, 간격=2)
    print(f"  {i}", end=" ")
print()  # 줄바꿈

# 역순 카운트다운
print("카운트다운:")
for i in range(5, 0, -1):  # 5, 4, 3, 2, 1 (간격 -1)
    print(f"  {i}", end=" ")
print()

# 📌 리스트/문자열 순회
# Java: for (String fruit : fruits) { ... }
# Python: for fruit in fruits: ...
fruits = ["사과", "바나나", "딸기"]
for fruit in fruits:
    print(f"  과일: {fruit}")

# 문자열도 순회 가능! (한 글자씩)
for char in "Hello":
    print(f"  글자: {char}")

# 📌 enumerate() — 인덱스와 값을 동시에!
# Java: for (int i = 0; i < list.size(); i++) {
#           String item = list.get(i);
#       }
# Python: for i, item in enumerate(list):
#
# enumerate()는 (인덱스, 값) 튜플을 반환합니다.
# 언패킹을 통해 idx와 fruit 두 변수로 받을 수 있습니다.
print("인덱스와 함께:")
for idx, fruit in enumerate(fruits):
    print(f"  [{idx}] {fruit}")

# 시작 인덱스 지정 (기본값은 0)
print("1부터 시작:")
for idx, fruit in enumerate(fruits, start=1):
    print(f"  {idx}. {fruit}")

# 📌 딕셔너리 순회
# .items() → (키, 값) 튜플을 순회
# .keys()  → 키만 순회
# .values() → 값만 순회
person = {"name": "홍길동", "age": 25, "city": "서울"}
for key, value in person.items():
    print(f"  {key} = {value}")

# 📌 zip() — 두 개 이상의 컬렉션을 동시에 순회!
# Java에는 없는 기능으로, 매우 편리합니다.
# 같은 인덱스의 요소들을 튜플로 묶어줍니다.
# 길이가 다르면 짧은 쪽에 맞춰 잘립니다.
names = ["김철수", "이영희", "박민수"]
scores = [90, 85, 92]
grades = ["A", "B", "A"]

for name, score, grade in zip(names, scores, grades):
    print(f"  {name}: {score}점 ({grade})")


# ----------------------------------------
# 3. while 반복문
# ----------------------------------------
# Java의 while과 동일한 개념입니다.
# 조건이 True인 동안 계속 반복합니다.
#
# ⚠️ 파이썬에는 do-while이 없습니다!
#   Java: do { ... } while (condition);
#   Python: while True: ... if not condition: break
print("\n=== while 반복문 ===")

count = 0
while count < 3:
    print(f"  count = {count}")
    count += 1  # ⚠️ 파이썬에는 count++ 연산자가 없습니다! += 1을 사용

# 📌 break / continue — Java와 동일
# break: 반복문 즉시 탈출
# continue: 현재 반복을 건너뛰고 다음 반복으로
print("break/continue:")
for i in range(10):
    if i == 3:
        continue  # 3을 건너뜀
    if i == 7:
        break     # 7에서 반복 종료
    print(f"  {i}", end=" ")
print()

# 📌 무한 루프 패턴
# Java: while(true) { ... }
# Python: while True: ...
# (주석 해제하면 실행됩니다)
# while True:
#     user_input = input("종료하려면 'q'를 입력: ")
#     if user_input == 'q':
#         break
#     print(f"입력한 값: {user_input}")


# ----------------------------------------
# 4. for-else — 파이썬만의 특별한 문법!
# ----------------------------------------
# 다른 언어에는 없는 파이썬만의 독특한 문법입니다.
# for/while 루프에 else를 붙일 수 있습니다.
#
# 규칙:
#   - break 없이 루프가 정상 종료되면 → else 블록 실행
#   - break로 루프가 중간에 끝나면 → else 블록 실행 안 됨
#
# 💡 "break를 만나지 않았다면(else) 실행"이라고 이해하세요!
# 이름이 헷갈린다면 "nobreak"라고 생각하면 됩니다.
print("\n=== for-else ===")

# 예시 1: 모든 요소 검사
numbers = [2, 4, 6, 8]
for num in numbers:
    if num % 2 != 0:
        print(f"{num}은 홀수!")
        break
else:
    # break 없이 루프가 끝나면(= 모든 요소가 짝수이면) 실행됨
    print("모두 짝수입니다!")

# 예시 2: 검색 결과 처리 — 가장 실용적인 활용!
# Java에서는 boolean found 변수를 따로 만들어야 하지만,
# 파이썬은 for-else로 깔끔하게 처리!
# Java:                                  Python:
# boolean found = false;                 for num in numbers:
# for (int num : numbers) {                  if num == target:
#     if (num == target) {                       print("찾았다!")
#         found = true; break;                   break
#     }                                  else:
# }                                          print("없습니다")
# if (!found) { ... }

target = 5
for num in numbers:
    if num == target:
        print(f"{target}을 찾았습니다!")
        break
else:
    print(f"{target}을 찾지 못했습니다.")


# ----------------------------------------
# 5. match-case (Python 3.10+)
# ----------------------------------------
# Java의 switch-case와 비슷하지만, "패턴 매칭"이라는
# 훨씬 강력한 기능을 제공합니다.
#
# Java:                              Python:
# switch(code) {                     match code:
#     case 200: ... break;               case 200: ...
#     case 404: ... break;               case 404: ...
#     default: ...                       case _: ...
# }
#
# 💡 _ (언더스코어)는 "나머지 모든 경우"를 뜻합니다 (Java의 default)
print("\n=== match-case ===")

status_code = 404

match status_code:
    case 200:
        message = "OK"
    case 301:
        message = "Moved Permanently"
    case 404:
        message = "Not Found"
    case 500:
        message = "Internal Server Error"
    case _:                              # default — 위의 어떤 case에도 안 걸리면 실행
        message = "Unknown"

print(f"HTTP {status_code}: {message}")

# 📌 패턴 매칭 — switch와 다른 강력한 기능!
# 단순히 값을 비교하는 것을 넘어,
# 데이터의 "구조"를 분해하면서 변수에 바인딩할 수 있습니다.
point = (0, 5)
match point:
    case (0, 0):                         # 정확히 (0, 0)과 일치할 때
        print("원점")
    case (x, 0):                         # y가 0일 때, x에 값이 바인딩됨
        print(f"X축 위: x={x}")
    case (0, y):                         # x가 0일 때, y에 값이 바인딩됨
        print(f"Y축 위: y={y}")
    case (x, y):                         # 나머지 모든 경우 (x, y에 값 바인딩)
        print(f"좌표: ({x}, {y})")

# 📌 여러 값 매칭 (OR 패턴)
command = "quit"
match command:
    case "quit" | "exit" | "q":          # Java: case "quit": case "exit": case "q":
        print("프로그램 종료")
    case "help" | "h":
        print("도움말 표시")
    case _:
        print(f"알 수 없는 명령: {command}")


# ----------------------------------------
# 🏋️ 연습 문제
# ----------------------------------------

# Q1. 1부터 100까지 숫자 중 3의 배수이면서 5의 배수인 것만 출력하세요
# 힌트: % (나머지 연산자)와 and 논리 연산자를 사용하세요
for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i)

# Q2. 구구단 출력 (2단 ~ 9단)
# 힌트: 이중 for문을 사용하세요. range(2, 10)은 2~9를 생성합니다.
for dan in range(2, 10):
    for i in range(1, 10):
        print(f"{dan} x {i} = {i * dan}")

# Q3. 리스트에서 최대값을 직접 구하세요 (max() 함수 사용 금지!)
# 힌트: 첫 번째 원소를 max_val로 놓고, 나머지와 비교하면서 갱신하세요.
nums = [23, 45, 12, 67, 34, 89, 11]
max_val = nums[0]
for num in nums:
    if num > max_val:
        max_val = num
print(f"최대값: {max_val}")
