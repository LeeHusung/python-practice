# ============================================
# 📘 04. 함수 (Functions)
# ============================================
#
# 🔑 핵심 개념:
#   파이썬의 함수는 Java의 메서드와 비슷하지만, 훨씬 유연합니다.
#
#   Java와의 핵심 차이:
#     1. 클래스 밖에서도 함수를 정의할 수 있음 (Java는 반드시 클래스 안)
#     2. 반환 타입을 선언하지 않아도 됨
#     3. 여러 개의 값을 한번에 반환할 수 있음
#     4. 함수 자체가 "객체"이므로 변수에 담거나 다른 함수에 전달 가능
#     5. 기본값 매개변수, *args, **kwargs 등 유연한 인자 처리
#
#   함수 정의 문법:
#     def 함수이름(매개변수1, 매개변수2):
#         """docstring (함수 설명)"""
#         코드
#         return 반환값

# ----------------------------------------
# 1. 기본 함수 정의
# ----------------------------------------
print("=== 기본 함수 ===")


# Java: public String greet(String name) { return "Hello " + name; }
# Python: def 키워드로 시작, 타입 선언 불필요
def greet(name):
    """인사 메시지를 반환합니다."""
    return f"Hello {name}"

print(greet("홍길동"))


# 반환값 없는 함수 → 자동으로 None 반환
def say_hello():
    print("안녕하세요!")

result = say_hello()
print(f"반환값: {result}")  # None


# ----------------------------------------
# 2. 기본값 매개변수 (Default Parameters)
# ----------------------------------------
# Java에서는 메서드 오버로딩이 필요하지만, 파이썬은 기본값 하나로 해결!
# ⚠️ 기본값 있는 매개변수는 반드시 뒤쪽에!
#   def func(a, b="기본값")    ✅
#   def func(a="기본값", b)    ❌ SyntaxError!
print("\n=== 기본값 매개변수 ===")


def create_user(name, age, role="일반회원"):
    return {"name": name, "age": age, "role": role}

user1 = create_user("홍길동", 25)             # role 생략 → "일반회원"
user2 = create_user("관리자", 30, "ADMIN")    # role 명시
print(f"user1: {user1}")
print(f"user2: {user2}")

# ⚠️ 함정! 기본값으로 가변 객체(list, dict)를 쓰지 마세요!
# 기본값은 함수 정의 시 "한 번만" 생성되어 모든 호출에서 공유됩니다.
# 잘못된 예:  def func(items=[]):   ← 위험! 호출마다 같은 리스트 공유
# 올바른 예:  def func(items=None): ← None 체크 후 새로 생성
#               if items is None: items = []


# ----------------------------------------
# 3. 키워드 인자 (Keyword Arguments)
# ----------------------------------------
# 매개변수 이름을 지정하여 순서 상관없이 전달 가능!
# Java의 Builder 패턴을 대체하는 효과
print("\n=== 키워드 인자 ===")


def send_email(to, subject, body, cc=None, bcc=None):
    print(f"  To: {to}")
    print(f"  Subject: {subject}")
    print(f"  Body: {body}")
    if cc:
        print(f"  CC: {cc}")

# 순서 상관없이 이름으로 전달!
send_email(
    subject="회의 안내",
    to="team@company.com",
    body="내일 오전 10시 회의입니다.",
    cc="manager@company.com"
)


# ----------------------------------------
# 4. *args와 **kwargs — 가변 인자
# ----------------------------------------
# *args   → 위치 인자들을 "튜플"로 받음
# **kwargs → 키워드 인자들을 "딕셔너리"로 받음
# Java: public int sum(int... numbers) → 배열로 받음
print("\n=== *args와 **kwargs ===")


# *args: 개수 제한 없이 인자를 받아 튜플로 저장
def add_all(*numbers):
    """여러 숫자의 합을 구합니다. numbers는 튜플로 들어옵니다."""
    print(f"  받은 인자(튜플): {numbers}")
    return sum(numbers)

print(f"합계: {add_all(1, 2, 3)}")        # 6
print(f"합계: {add_all(1, 2, 3, 4, 5)}")  # 15


# **kwargs: 키워드 인자를 딕셔너리로 받음
def print_info(**kwargs):
    """kwargs는 딕셔너리로 들어옵니다."""
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print_info(name="홍길동", age=25, job="개발자")

# 둘 다 함께 사용 (순서: 일반 → *args → 키워드 → **kwargs)
def flexible(required, *args, **kwargs):
    print(f"  필수: {required}")
    print(f"  추가 위치 인자: {args}")
    print(f"  추가 키워드 인자: {kwargs}")

print("\n복합 사용:")
flexible("첫번째", "두번째", "세번째", key1="값1", key2="값2")

# 📌 언패킹 호출 (반대 방향 — 리스트/딕셔너리를 풀어서 전달)
def add(a, b, c):
    return a + b + c

nums = [1, 2, 3]
print(f"리스트 언패킹: {add(*nums)}")       # add(1, 2, 3)과 동일

params = {"a": 10, "b": 20, "c": 30}
print(f"딕셔너리 언패킹: {add(**params)}")  # add(a=10, b=20, c=30)과 동일


# ----------------------------------------
# 5. 람다 함수 (Lambda) — 익명 함수
# ----------------------------------------
# 이름 없는 한 줄짜리 함수. 주로 정렬/필터링에서 사용.
# Java: (x, y) -> x + y
# Python: lambda x, y: x + y
# ⚠️ 한 줄 표현식만 가능, 복잡하면 def 사용!
print("\n=== 람다 함수 ===")

add_lambda = lambda x, y: x + y
print(f"3 + 5 = {add_lambda(3, 5)}")

# 📌 실전: 정렬 기준으로 가장 자주 사용!
students = [
    {"name": "김철수", "score": 85},
    {"name": "이영희", "score": 92},
    {"name": "박민수", "score": 78},
]

# Java: students.sort(Comparator.comparing(s -> s.getScore()));
students.sort(key=lambda s: s["score"], reverse=True)
for s in students:
    print(f"  {s['name']}: {s['score']}점")

# 📌 map(), filter() — 함수형 스타일 (참고용)
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, numbers))     # [1, 4, 9, 16, 25]
evens = list(filter(lambda x: x % 2 == 0, numbers))  # [2, 4]
print(f"제곱: {squared}")
print(f"짝수: {evens}")

# 💡 파이썬에서는 map/filter보다 리스트 컴프리헨션을 더 선호!
squared_v2 = [x**2 for x in numbers]            # map 대체
evens_v2 = [x for x in numbers if x % 2 == 0]   # filter 대체


# ----------------------------------------
# 6. 여러 값 반환 — Java에는 없는 기능!
# ----------------------------------------
# Java: 여러 값 반환하려면 별도 클래스/Record 필요
# Python: 콤마로 나열하면 자동으로 튜플로 반환!
print("\n=== 여러 값 반환 ===")


def get_min_max(numbers):
    """최솟값과 최댓값을 반환 (튜플)"""
    return min(numbers), max(numbers)

data = [23, 45, 12, 67, 34, 89, 11]
min_val, max_val = get_min_max(data)  # 언패킹
print(f"최소: {min_val}, 최대: {max_val}")

# 3개 이상도 가능!
def get_statistics(numbers):
    total = sum(numbers)
    count = len(numbers)
    average = total / count
    return total, count, average

total, count, avg = get_statistics(data)
print(f"합계: {total}, 개수: {count}, 평균: {avg:.1f}")


# ----------------------------------------
# 7. 타입 힌팅 (Type Hints)
# ----------------------------------------
# Python 3.5+, 매개변수와 반환값의 타입을 명시
# ⚠️ "힌트"일 뿐, 강제가 아님! (Java와 가장 큰 차이)
#   → 잘못된 타입을 넣어도 실행됨 (런타임에서 에러 가능)
# 
# 왜 사용?
#   1. IDE 자동 완성/타입 체크 (IntelliJ에서도!)
#   2. 코드 가독성 향상
#   3. mypy로 정적 타입 검사 가능
#   4. FastAPI가 이 기능을 적극 활용! (자동 검증/문서화)
print("\n=== 타입 힌팅 ===")


def calculate_bmi(weight: float, height_cm: float) -> float:
    """BMI를 계산합니다."""
    height_m = height_cm / 100
    return round(weight / (height_m ** 2), 1)

bmi = calculate_bmi(70, 175)
print(f"BMI: {bmi}")

# Optional — 값이 없을 수 있음을 표현 (Java의 Optional<T>과 비슷)
from typing import Optional

def find_user(user_id: int) -> Optional[dict]:
    """사용자를 찾습니다. 없으면 None 반환."""
    users = {1: {"name": "홍길동"}, 2: {"name": "이영희"}}
    return users.get(user_id)

print(f"찾은 사용자: {find_user(1)}")
print(f"없는 사용자: {find_user(999)}")


# ----------------------------------------
# 8. Docstring — Java의 Javadoc과 비슷
# ----------------------------------------
# 함수 첫 줄에 삼중 따옴표로 작성하는 문서화 문자열
# help(함수) 또는 함수.__doc__으로 확인 가능
# Google 스타일이 가장 일반적:

def divide(a: float, b: float) -> float:
    """
    두 수를 나눕니다.

    Args:
        a: 피제수 (나눠지는 수)
        b: 제수 (나누는 수)

    Returns:
        나눗셈 결과

    Raises:
        ValueError: b가 0일 때
    """
    if b == 0:
        raise ValueError("0으로 나눌 수 없습니다")
    return a / b


# ----------------------------------------
# 9. 함수는 "일급 객체" (First-Class Object)
# ----------------------------------------
# 파이썬 함수는 객체이므로:
#   1. 변수에 할당 가능
#   2. 다른 함수의 인자로 전달 가능
#   3. 리스트/딕셔너리에 담기 가능
# Java의 Function<T,R> 인터페이스 없이 직접 가능!
print("\n=== 일급 객체로서의 함수 ===")


def add_fn(a, b): return a + b
def sub_fn(a, b): return a - b

# 변수에 할당 (괄호 없이!)
operation = add_fn
print(f"operation(3, 2) = {operation(3, 2)}")

# 딕셔너리에 담기 — if/elif 체인을 대체하는 패턴!
operations = {"+": add_fn, "-": sub_fn, "*": lambda a, b: a * b}
op = "+"
result = operations[op](10, 3)
print(f"10 {op} 3 = {result}")


# ----------------------------------------
# 🏋️ 연습 문제
# ----------------------------------------

# Q1. 짝수만 필터링하는 함수
def filter_even(numbers: list[int]) -> list[int]:
    return [num for num in numbers if num % 2 == 0]
print(filter_even([1, 2, 3, 4, 5, 6]))  # [2, 4, 6]

# Q2. HTML 태그 생성 함수 (**kwargs 활용)
# def create_tag(tag_name: str, text: str, **attrs) -> str:
    # create_tag("a", "클릭", href="https://google.com")
    # → '<a href="https://google.com">클릭</a>'
    # ???
def create_tag(tag_name: str, text: str, **attrs) -> str:
    # attrs 딕셔너리를 ' key="value"' 형태의 문자열로 변환
    attrs_str = ""
    for key, value in attrs.items():
        attrs_str += f' {key}="{value}"'
    return f"<{tag_name}{attrs_str}>{text}</{tag_name}>"
# 테스트
print(create_tag("a", "클릭", href="https://google.com", target="_blank"))
# → <a href="https://google.com" target="_blank">클릭</a>
print(create_tag("p", "안녕하세요"))
# → <p>안녕하세요</p>
# Q3. 피보나치 수열의 n번째 값 반환
# 규칙: f(0)=0, f(1)=1, f(n)=f(n-1)+f(n-2)
def fibonacci(n: int) -> int:
    if n == 0:
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci(10))  # 55
