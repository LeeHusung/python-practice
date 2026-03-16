# ============================================
# 📘 01. 변수와 자료형 (Variables & Data Types)
# ============================================
#
# 🔑 핵심 개념:
#   파이썬은 "동적 타이핑(Dynamic Typing)" 언어입니다.
#   Java에서는 반드시 `int age = 25;` 처럼 타입을 선언해야 하지만,
#   파이썬은 값을 할당하면 인터프리터가 알아서 타입을 추론합니다.
#
#   또한 파이썬에서는 모든 것이 "객체"입니다.
#   Java의 int(원시타입)와 달리, 파이썬의 int도 객체라서 메서드를 가지고 있습니다.
#   예: (42).bit_length() → 6
#
#   변수는 실제로 "값을 저장"하는 게 아니라,
#   메모리에 있는 객체를 "가리키는 이름표(참조)"입니다.
#   Java의 참조 변수와 같은 개념이지만, 원시타입 없이 전부 참조입니다.

# ----------------------------------------
# 1. 기본 자료형
# ----------------------------------------
#
# 파이썬의 기본 자료형은 크게 5가지입니다:
#   - int    : 정수 (크기 제한 없음! Java의 BigInteger처럼 무한대 가능)
#   - float  : 실수 (Java의 double과 동일, 64비트 부동소수점)
#   - str    : 문자열 (Java의 String과 동일, 불변 immutable)
#   - bool   : 참/거짓 (True/False — 첫 글자 대문자 주의!)
#   - None   : 값이 없음 (Java의 null에 해당)
#
# ⚠️ Java와의 차이:
#   - 문장 끝에 세미콜론(;) 없음
#   - 변수 타입 선언 없음 (String name → name)
#   - char 타입이 없음 (한 글자도 str)

# 정수 (int)
# Java에서는 int는 32비트(-21억 ~ 21억), long은 64비트 제한이 있지만,
# 파이썬의 int는 메모리가 허용하는 한 무한히 큰 수를 다룰 수 있습니다!
age = 25
big_number = 999_999_999_999_999  # 언더스코어(_)로 숫자를 끊어 가독성 향상 (실제 값에 영향 없음)
very_big = 10 ** 100              # 10의 100제곱도 문제없음! (Java에서는 BigInteger 필요)

# 실수 (float)
# 내부적으로 Java의 double과 같은 IEEE 754 64비트 부동소수점입니다.
# 주의: 0.1 + 0.2 == 0.3은 False! (부동소수점 오차)
height = 175.5
pi = 3.14159

# 문자열 (str)
# 작은따옴표(''), 큰따옴표("") 모두 사용 가능 — 기능 차이 없음!
# Java에서는 char='a', String="hello" 구분이 있지만 파이썬은 전부 str입니다.
name = "홍길동"
greeting = '안녕하세요'

# 여러 줄 문자열 — 삼중 따옴표(""" 또는 ''') 사용
# Java에서는 15+ 버전의 Text Block(""")과 비슷합니다.
poem = """장미는 붉고
하늘은 파랗다
파이썬은 재밌다"""

# 불리언 (bool)
# Java: true / false (소문자)
# Python: True / False (첫 글자 대문자!)
# 내부적으로 bool은 int의 서브클래스입니다. True == 1, False == 0
is_student = True   # Java: boolean isStudent = true;
is_working = False  # Java: boolean isWorking = false;

# None — Java의 null에 해당
# "아무 값도 없다"를 나타냅니다.
# 비교할 때 == 대신 is를 사용하는 것이 관례입니다.
# 예: if value is None:  (O)
#     if value == None:  (X, 동작은 하지만 권장하지 않음)
value = None


# ----------------------------------------
# 2. 타입 확인
# ----------------------------------------
# type() 함수로 변수의 타입을 확인할 수 있습니다.
# Java의 getClass()와 비슷한 역할입니다.
# isinstance()를 쓰면 특정 타입인지 True/False로 확인 가능합니다.
#   예: isinstance(age, int) → True
print("=== 타입 확인 ===")
print(f"age의 타입: {type(age)}")          # <class 'int'>
print(f"height의 타입: {type(height)}")    # <class 'float'>
print(f"name의 타입: {type(name)}")        # <class 'str'>
print(f"is_student의 타입: {type(is_student)}")  # <class 'bool'>
print(f"value의 타입: {type(value)}")      # <class 'NoneType'>

# isinstance() 사용 예시
print(f"age는 int인가? {isinstance(age, int)}")        # True
print(f"age는 str인가? {isinstance(age, str)}")        # False
print(f"age는 int 또는 float인가? {isinstance(age, (int, float))}")  # True — 여러 타입 동시 확인!


# ----------------------------------------
# 3. 타입 변환 (Type Casting)
# ----------------------------------------
# Java에서는 (int)"42" 가 불가능하고 Integer.parseInt("42")를 사용합니다.
# 파이썬에서는 int(), str(), float(), bool() 같은 생성자 함수를 사용합니다.
# 잘못된 변환 시 ValueError가 발생합니다.
#   예: int("hello") → ValueError: invalid literal for int()
print("\n=== 타입 변환 ===")

# 문자열 → 정수
num_str = "42"
num_int = int(num_str)      # Java의 Integer.parseInt("42")와 같음
print(f"'{num_str}' → {num_int} (타입: {type(num_int)})")

# 정수 → 문자열
age_str = str(age)           # Java의 String.valueOf(age)와 같음
print(f"{age} → '{age_str}' (타입: {type(age_str)})")

# 정수 → 실수
age_float = float(age)       # 25 → 25.0
print(f"{age} → {age_float} (타입: {type(age_float)})")

# 실수 → 정수 (소수점 버림! 반올림 아님!)
# 반올림이 필요하면 round() 함수를 사용하세요.
#   round(175.5) → 176
#   round(175.4) → 175
height_int = int(height)     # 175.5 → 175 (버림)
print(f"{height} → {height_int} (소수점 버림!)")

# bool 변환 — 어떤 값이든 bool()로 변환 가능
# Falsy 값: 0, 0.0, "", [], {}, set(), None, False → 전부 False
# 나머지는 전부 True (Truthy)
print(f"bool(0) = {bool(0)}")          # False
print(f"bool(42) = {bool(42)}")        # True
print(f"bool('') = {bool('')}")        # False (빈 문자열)
print(f"bool('hello') = {bool('hello')}")  # True


# ----------------------------------------
# 4. f-string (문자열 포매팅) ⭐️
# ----------------------------------------
# Python 3.6에서 도입된 기능으로, 문자열 안에 변수나 표현식을 넣을 수 있습니다.
# 문자열 앞에 f를 붙이고, 중괄호 {} 안에 변수/표현식을 넣습니다.
#
# Java 비교:
#   Java: String.format("이름: %s, 나이: %d", name, age)
#   Python: f"이름: {name}, 나이: {age}"
#
# f-string 이전에는 이런 방법들이 있었지만, f-string이 가장 현대적이고 권장됩니다:
#   1. % 포매팅:     "이름: %s" % name            (C 스타일, 구식)
#   2. .format():    "이름: {}".format(name)       (Python 3 초기)
#   3. f-string:     f"이름: {name}"               (Python 3.6+, 권장! ⭐️)
print("\n=== f-string ===")

# 기본 사용법
print(f"이름: {name}, 나이: {age}")

# 중괄호 안에서 표현식(계산식, 함수 호출 등) 사용 가능!
print(f"내년 나이: {age + 1}")
print(f"이름 길이: {len(name)}글자")
print(f"대문자: {name.upper()}")  # Java의 name.toUpperCase()

# 포맷 지정 — 콜론(:) 뒤에 포맷 코드를 넣음
price = 1234567
print(f"가격: {price:,}원")       # 천 단위 콤마: 1,234,567원
print(f"PI: {pi:.2f}")            # 소수점 2자리: 3.14
print(f"비율: {0.856:.1%}")       # 퍼센트 표시: 85.6%
print(f"정렬: {'왼쪽':<10}|끝")    # 왼쪽 정렬, 10칸 확보
print(f"정렬: {'오른쪽':>10}|끝")   # 오른쪽 정렬, 10칸 확보
print(f"정렬: {'가운데':^10}|끝")   # 가운데 정렬, 10칸 확보


# ----------------------------------------
# 5. 변수 할당 팁
# ----------------------------------------
# 파이썬은 여러 가지 편리한 할당 방법을 제공합니다.
print("\n=== 변수 할당 팁 ===")

# 다중 할당 — 한 줄에 여러 변수를 동시에 할당
# 내부적으로 오른쪽이 튜플 (1, 2, 3)으로 만들어지고, 왼쪽에 언패킹됩니다.
x, y, z = 1, 2, 3
print(f"x={x}, y={y}, z={z}")

# 값 교환 (Swap)
# Java:   int temp = x; x = y; y = temp;  (3줄)
# Python: x, y = y, x                      (1줄!)
# 이것이 가능한 이유: 오른쪽의 (y, x)가 먼저 튜플로 만들어진 뒤 할당되기 때문
x, y = y, x
print(f"교환 후: x={x}, y={y}")

# 같은 값 할당
a = b = c = 0
print(f"a={a}, b={b}, c={c}")

# 💡 파이썬에는 ++, -- 연산자가 없습니다!
# Java: count++;
# Python: count += 1
count = 0
count += 1   # count = count + 1 의 축약
count -= 1   # count = count - 1 의 축약
count *= 2   # count = count * 2 의 축약


# ----------------------------------------
# 6. 산술 연산자
# ----------------------------------------
# Java와 거의 동일하지만 몇 가지 차이가 있습니다!
print("\n=== 산술 연산자 ===")

a, b = 10, 3
print(f"{a} + {b} = {a + b}")     # 덧셈: 13
print(f"{a} - {b} = {a - b}")     # 뺄셈: 7
print(f"{a} * {b} = {a * b}")     # 곱셈: 30
print(f"{a} / {b} = {a / b}")     # 나눗셈: 3.333... ← 항상 float 반환!
print(f"{a} // {b} = {a // b}")   # 정수 나눗셈 (몫): 3 ← Java의 10/3과 같음
print(f"{a} % {b} = {a % b}")     # 나머지: 1
print(f"{a} ** {b} = {a ** b}")   # 거듭제곱: 1000 ← Java의 Math.pow()와 같음

# ⚠️ Java와의 중요한 차이!
# Java:   10 / 3 = 3    (정수끼리 나누면 정수)
# Python: 10 / 3 = 3.33  (/ 는 항상 float 반환!)
# Python: 10 // 3 = 3    (// 를 써야 Java의 정수 나눗셈과 같음)


print("\n=== 연습 문제 ===")

# ----------------------------------------
# 🏋️ 연습 문제
# ----------------------------------------
# 아래 주석을 풀고 직접 코드를 작성해보세요!

# Q1. 본인의 이름, 나이, 키를 변수에 저장하고 f-string으로 출력하세요
my_name = "leehuseong"
my_age = 30
my_height = 180
print(f"저는 {my_name}이고, {my_age}살이며, 키는 {my_height}cm입니다.")

# Q2. 온도를 섭씨 → 화씨로 변환하세요 (공식: F = C * 9/5 + 32)
celsius = 36.5
fahrenheit = celsius * 9/5 + 32
print(f"{celsius}°C = {fahrenheit}°F")

# Q3. 두 수를 입력받아 합, 차, 곱, 몫을 출력하세요
a = int(input("첫 번째 숫자: "))
b = int(input("두 번째 숫자: "))
print(f"합: {a + b}, 차: {a - b}, 곱: {a * b}, 몫: {a / b}")
