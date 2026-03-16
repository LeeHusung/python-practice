# ============================================
# 📘 02. 컬렉션 (Collections)
# ============================================
#
# 🔑 핵심 개념:
#   파이썬에는 4가지 기본 컬렉션이 있습니다:
#     1. list  — 순서 O, 중복 O, 수정 O (Java의 ArrayList)
#     2. tuple — 순서 O, 중복 O, 수정 X (불변! Java에 없음, Record와 약간 비슷)
#     3. dict  — 순서 O(3.7+), 키 중복 X, 수정 O (Java의 HashMap)
#     4. set   — 순서 X, 중복 X, 수정 O (Java의 HashSet)
#
#   Java와의 가장 큰 차이점:
#     - import 없이 바로 사용 가능! (java.util.* 임포트 불필요)
#     - 제네릭 없이 아무 타입이나 섞어서 담을 수 있음
#     - 리터럴 문법으로 간결하게 생성 가능 ([], {}, ())
from collections import Counter

# ----------------------------------------
# 1. 리스트 (List) — Java의 ArrayList
# ----------------------------------------
# 가장 많이 사용하는 컬렉션입니다.
# 대괄호 []로 생성하며, 순서가 있고, 중복을 허용하고, 수정이 가능합니다.
#
# Java 비교:
#   Java: List<String> fruits = new ArrayList<>(Arrays.asList("사과", "바나나"));
#   Python: fruits = ["사과", "바나나"]
#
# ⚠️ Java의 배열(int[])과 ArrayList를 합친 것과 비슷합니다.
#   파이썬에는 별도의 "배열" 타입이 없고, list가 그 역할을 합니다.
print("=== 리스트 (List) ===")

fruits = ["사과", "바나나", "딸기"]
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", True, 3.14]  # 서로 다른 타입도 하나의 리스트에! (Java에서는 List<Object>)

# 📌 인덱싱 (Indexing)
# 0부터 시작하는 것은 Java와 동일하지만,
# 파이썬은 음수 인덱스를 지원합니다! (-1은 마지막, -2는 끝에서 두 번째)
#
#  인덱스:    0       1       2
#           "사과"  "바나나"  "딸기"
#  음수:     -3      -2      -1
print(f"첫 번째 과일: {fruits[0]}")    # 사과
print(f"마지막 과일: {fruits[-1]}")     # 딸기 ← 음수 인덱스!
print(f"끝에서 두 번째: {fruits[-2]}")  # 바나나

# 📌 슬라이싱 (Slicing) — Java에는 없는 파이썬의 강력한 기능!
# 문법: list[시작:끝:간격]
# - 시작 인덱스는 포함, 끝 인덱스는 미포함 (수학의 [시작, 끝) 구간)
# - 시작 생략 시 0부터, 끝 생략 시 마지막까지
# - 원본을 수정하지 않고 새 리스트를 반환합니다
print(f"1~3번: {numbers[1:4]}")         # [2, 3, 4] — 인덱스 1, 2, 3 (4는 미포함!)
print(f"처음~2번: {numbers[:3]}")       # [1, 2, 3] — 처음부터 인덱스 2까지
print(f"3번~끝: {numbers[3:]}")         # [4, 5] — 인덱스 3부터 끝까지
print(f"전체 복사: {numbers[:]}")        # [1, 2, 3, 4, 5] — 리스트 얕은 복사
print(f"짝수 인덱스만: {numbers[::2]}")  # [1, 3, 5] — 2칸씩 건너뛰기
print(f"역순: {numbers[::-1]}")          # [5, 4, 3, 2, 1] — 뒤집기!

# 📌 주요 메서드
# Java의 ArrayList 메서드와 비교하며 학습해보세요.
fruits.append("포도")                    # Java: list.add("포도") — 끝에 추가
print(f"현재 과일: {fruits}")
fruits.insert(1, "오렌지")               # Java: list.add(1, "오렌지") — 위치 지정 추가
print(f"현재 과일: {fruits}")
fruits.remove("바나나")                  # Java: list.remove("바나나") — 값으로 삭제
print(f"현재 과일: {fruits}")
popped = fruits.pop()                    # Java: list.remove(list.size()-1) — 마지막 요소를 꺼내서 반환
print(f"현재 과일: {fruits}")
popped_at = fruits.pop(0)               # Java: list.remove(0) — 인덱스 지정 pop
print(f"현재 과일: {fruits}")
print(f"pop() 결과: {popped}, pop(0) 결과: {popped_at}")

# 리스트 길이
# Java: list.size()
# Python: len(list) — 내장 함수 사용 (len은 모든 컬렉션에서 사용 가능)
print(f"과일 수: {len(fruits)}")

# 리스트 정렬
# .sort()     → 원본 리스트를 직접 수정 (반환값: None)
# sorted()    → 새 리스트를 반환하고 원본은 유지
nums = [3, 1, 4, 1, 5, 9, 2, 6]
nums.sort()                              # 오름차순 정렬 (원본 수정됨!)
print(f"정렬: {nums}")
nums.sort(reverse=True)                  # 내림차순 정렬
print(f"역순 정렬: {nums}")

original = [3, 1, 2]
sorted_list = sorted(original)           # 원본 유지, 새 리스트 반환
print(f"원본: {original}, 정렬된 새 리스트: {sorted_list}")

# 📌 in 연산자 — 포함 여부 확인
# Java: list.contains("사과")
# Python: "사과" in list — 훨씬 직관적!
fruits = ["사과", "딸기", "오렌지"]
print(f"'사과' in fruits: {'사과' in fruits}")      # True
print(f"'포도' not in fruits: {'포도' not in fruits}")  # True

# 📌 리스트 합치기
list1 = [1, 2, 3]
list2 = [4, 5, 6]
combined = list1 + list2                  # [1, 2, 3, 4, 5, 6] — 새 리스트 생성
list1.extend(list2)                       # list1에 list2 요소를 직접 추가
print(f"+ 연산: {combined}")
print(f"extend: {list1}")

# 📌 리스트 반복
repeated = ["hello"] * 3                  # ['hello', 'hello', 'hello']
print(f"반복: {repeated}")


# ----------------------------------------
# 2. 튜플 (Tuple) — 불변(immutable) 리스트
# ----------------------------------------
# 소괄호 ()로 생성하며, 한번 만들면 수정이 불가능합니다.
# Java에는 직접 대응하는 게 없지만, Java 16+의 Record와 비슷한 용도입니다.
#
# 🔑 왜 리스트가 아니라 튜플을 쓸까?
#   1. 수정되면 안 되는 데이터를 보호 (좌표, RGB 값, 설정 등)
#   2. 딕셔너리의 key로 사용 가능 (리스트는 불가!)
#   3. 리스트보다 메모리를 적게 사용하고 약간 더 빠름
#   4. 함수에서 여러 값을 반환할 때 자동으로 튜플이 됨
print("\n=== 튜플 (Tuple) ===")

coordinates = (37.5665, 126.9780)  # 서울 좌표
rgb = (255, 128, 0)
singleton = (42,)                   # 요소가 1개인 튜플은 쉼표 필수! (42)는 그냥 정수임

# 인덱싱, 슬라이싱은 리스트와 동일
print(f"위도: {coordinates[0]}")
print(f"경도: {coordinates[1]}")

# 📌 언패킹 (Unpacking) — 매우 자주 사용하는 패턴!
# 튜플(또는 리스트)의 각 요소를 개별 변수에 할당하는 것
lat, lng = coordinates               # 2개의 변수에 2개의 값을 분해
print(f"위도: {lat}, 경도: {lng}")

r, g, b = rgb                        # 3개의 변수에 3개의 값을 분해
print(f"R: {r}, G: {g}, B: {b}")

# 별표(*)를 사용한 확장 언패킹
first, *rest = [1, 2, 3, 4, 5]       # first=1, rest=[2, 3, 4, 5]
print(f"첫 번째: {first}, 나머지: {rest}")

first, *middle, last = [1, 2, 3, 4, 5]
print(f"첫: {first}, 중간: {middle}, 끝: {last}")  # 중간=[2, 3, 4]

# 튜플은 수정 불가!
# coordinates[0] = 0  # ❌ TypeError: 'tuple' object does not support item assignment


# ----------------------------------------
# 3. 딕셔너리 (Dict) — Java의 HashMap
# ----------------------------------------
# 중괄호 {}와 콜론(:)으로 키-값 쌍을 저장합니다.
# Python 3.7+부터 삽입 순서가 보장됩니다 (Java의 LinkedHashMap과 비슷).
#
# Java 비교:
#   Java: Map<String, Object> map = new HashMap<>();
#         map.put("name", "홍길동");
#   Python: person = {"name": "홍길동"}
#
# 🔑 키(key)의 조건:
#   - 불변(immutable) 타입만 가능: str, int, float, tuple 등
#   - list, dict, set은 키로 사용 불가! (변경 가능하므로)
print("\n=== 딕셔너리 (Dict) ===")

person = {
    "name": "홍길동",
    "age": 25,
    "city": "서울"
}

# 📌 접근 방법 2가지
# 1. 대괄호 [] — 키가 없으면 KeyError 발생!
print(f"이름: {person['name']}")

# 2. get() — 키가 없어도 에러 안남, 기본값 지정 가능 (권장!)
# Java의 map.getOrDefault("job", "미정")과 같은 역할
print(f"직업: {person.get('job', '미정')}")    # 키 없으면 '미정' 반환
print(f"이름: {person.get('name', '없음')}")   # 키 있으면 해당 값 반환

# 📌 추가 / 수정 / 삭제
person["job"] = "개발자"         # 키가 없으면 추가, 있으면 수정
person["age"] = 26              # 기존 값 수정
print(f"추가/수정 후: {person}")

del person["city"]              # 키로 삭제
print(f"삭제 후: {person}")

# pop()으로 삭제하면서 값을 받을 수 있음
removed_job = person.pop("job", None)  # 두 번째 인자는 키 없을 때 기본값
print(f"꺼낸 값: {removed_job}")

# 📌 주요 메서드
person = {"name": "홍길동", "age": 25, "job": "개발자"}
print(f"키 목록: {list(person.keys())}")      # ['name', 'age', 'job']
print(f"값 목록: {list(person.values())}")    # ['홍길동', 25, '개발자']
print(f"키-값 쌍: {list(person.items())}")    # [('name', '홍길동'), ('age', 25), ...]

# 📌 딕셔너리 순회 — items()로 키와 값을 동시에!
# Java: for (Map.Entry<String, Object> entry : map.entrySet()) { ... }
# Python: for key, value in dict.items(): ...
print("\n--- 순회 ---")
for key, value in person.items():
    print(f"  {key}: {value}")

# 📌 딕셔너리 컴프리헨션 (나중에 자세히 배움!)
# 한 줄로 딕셔너리 생성하는 고급 문법
squares = {x: x**2 for x in range(1, 6)}
print(f"제곱 딕셔너리: {squares}")  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}

# 📌 키 존재 확인
print(f"'name' in person: {'name' in person}")      # True
print(f"'email' in person: {'email' in person}")     # False


# ----------------------------------------
# 4. 셋 (Set) — Java의 HashSet
# ----------------------------------------
# 중괄호 {}로 생성하며, 순서가 없고 중복을 허용하지 않습니다.
# 수학의 집합과 동일한 개념이며, 집합 연산(합집합, 교집합 등)을 지원합니다.
#
# ⚠️ 주의: 빈 셋은 set()으로 생성! ({}는 빈 딕셔너리)
#   empty_set = set()     # ✅ 빈 셋
#   empty_dict = {}       # ⚠️ 빈 딕셔너리!
#
# 🔑 주로 사용하는 경우:
#   1. 중복 제거 (리스트 → 셋 → 리스트)
#   2. 멤버십 테스트 (in 연산이 리스트보다 훨씬 빠름! O(1) vs O(n))
#   3. 집합 연산 (교집합, 합집합, 차집합)
print("\n=== 셋 (Set) ===")

colors = {"빨강", "파랑", "초록"}
numbers_set = {1, 2, 3, 4, 5}
empty_set = set()                        # 빈 셋은 반드시 set()으로!

# 중복 자동 제거
duplicated = {1, 2, 2, 3, 3, 3}
print(f"중복 제거: {duplicated}")          # {1, 2, 3}

# 📌 추가/삭제
colors.add("노랑")                        # 하나 추가
colors.update(["보라", "주황"])            # 여러 개 추가 (리스트, 셋 등 가능)
colors.discard("파랑")                    # 삭제 (없어도 에러 안남)
# colors.remove("파랑")                   # 삭제 (없으면 KeyError!)
print(f"colors: {colors}")

# 📌 집합 연산 — 파이썬 셋의 핵심!
# 기호와 메서드 두 가지 방법이 있습니다.
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(f"합집합   (A ∪ B): {a | b}")       # {1, 2, 3, 4, 5, 6}  — a.union(b)
print(f"교집합   (A ∩ B): {a & b}")       # {3, 4}               — a.intersection(b)
print(f"차집합   (A - B): {a - b}")       # {1, 2}               — a.difference(b)
print(f"대칭차집합(A △ B): {a ^ b}")      # {1, 2, 5, 6}         — a.symmetric_difference(b)

# 부분집합 / 상위집합 확인
c = {1, 2}
print(f"c ⊂ a (부분집합): {c.issubset(a)}")       # True
print(f"a ⊃ c (상위집합): {a.issuperset(c)}")    # True

# 💡 활용: 리스트에서 중복 제거
names = ["김", "이", "박", "김", "이"]
unique_names = list(set(names))          # 셋으로 중복 제거 후 다시 리스트로
print(f"중복 제거: {unique_names}")

# 💡 활용: 빠른 멤버십 테스트
# 리스트의 in: O(n) — 하나씩 비교
# 셋의 in: O(1) — 해시 기반 즉시 확인
big_list = list(range(1000000))          # 100만 개 리스트
big_set = set(range(1000000))            # 100만 개 셋
# big_list에서 999999 찾기: 느림 (최악 100만 번 비교)
# big_set에서 999999 찾기: 즉시! (해시 테이블 조회)


# ----------------------------------------
# 📊 Java vs Python 컬렉션 한눈에 비교
# ----------------------------------------
# Java ArrayList     →  Python list       (순서O, 중복O, 수정O)
# Java LinkedList    →  Python list       (파이썬은 구분 없음)
# Java HashMap       →  Python dict       (키-값 쌍)
# Java LinkedHashMap →  Python dict       (3.7+부터 순서 보장)
# Java HashSet       →  Python set        (중복X)
# Java int[]         →  Python list       (별도 배열 타입 없음)
# Java Record        →  Python tuple      (불변 데이터)
# Java Collections.unmodifiableList → Python tuple  (불변 시퀀스)
# (없음)             →  Python frozenset  (불변 셋)


# ----------------------------------------
# 🏋️ 연습 문제
# ----------------------------------------

# Q1. 학생 성적 딕셔너리를 만들고, 평균 점수를 구하세요
# 힌트: dict.values()로 값 목록을 가져오고, sum()과 len()을 사용하세요
scores = {"수학": 90, "영어": 85, "과학": 92}
average = sum(scores.values())/ len(scores)
print(f"평균 점수: {average}")

# Q2. 두 리스트의 공통 원소를 셋을 이용해 구하세요
# 힌트: set()으로 변환 후 교집합 연산(&)을 사용하세요
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common = set(list1) & set(list2)
print(f"공통 원소: {common}")

# Q3. 문자열에서 각 글자의 등장 횟수를 딕셔너리로 만드세요
# 힌트: for문으로 한 글자씩 순회하면서 딕셔너리에 카운트하세요
text = "hello world"
char_count = {}
for t in text:
    if t in char_count:
        char_count[t] += 1
    else:
        char_count[t] = 1
# 여기에 코드를 작성하세요
print(char_count)
