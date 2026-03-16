# ============================================
# 📘 05. 클래스와 OOP (Object-Oriented Programming)
# ============================================
#
# 🔑 핵심 개념:
#   파이썬도 Java처럼 클래스 기반 OOP를 지원합니다.
#   하지만 Java보다 훨씬 유연하고 자유롭습니다.
#
#   Java와의 핵심 차이:
#     1. 접근 제어자(public/private/protected)가 없음 → 관례로 구분
#     2. 인터페이스 대신 ABC(추상 기본 클래스) 또는 덕 타이핑 사용
#     3. getter/setter 대신 @property 데코레이터 사용
#     4. 모든 메서드의 첫 번째 인자는 self (Java의 this와 같은 역할)
#     5. 다중 상속 지원! (Java는 단일 상속 + 인터페이스)
#     6. 메서드 오버로딩 없음 (기본값 매개변수로 대체)
#
#   ⚠️ self가 왜 필요한가?
#     Java에서는 this가 암묵적으로 전달되지만,
#     파이썬에서는 self를 명시적으로 첫 번째 매개변수로 써야 합니다.
#     호출 시에는 자동 전달되므로 person.greet() 처럼 사용합니다.

# ----------------------------------------
# 1. 기본 클래스
# ----------------------------------------
# Java:                              Python:
# public class Person {               class Person:
#     private String name;                def __init__(self, name, age):
#     private int age;                        self.name = name
#     public Person(String name,              self.age = age
#                   int age) {
#         this.name = name;            # __init__은 Java의 생성자
#         this.age = age;              # self는 Java의 this
#     }
# }
#
# 📌 던더(Dunder) 메서드 = __이름__ 형태의 특수 메서드
#   __init__  : 생성자 (Java Constructor)
#   __str__   : 문자열 표현 (Java toString())
#   __eq__    : 동등성 비교 (Java equals())
#   __repr__  : 개발자용 문자열 표현
#   __len__   : len() 호출 시 실행
#   __hash__  : hash() 호출 시 실행
print("=== 기본 클래스 ===")


class Person:
    """사람을 나타내는 클래스"""

    # 생성자 — Java의 public Person(String name, int age) { ... }
    def __init__(self, name: str, age: int):
        self.name = name     # Java의 this.name = name
        self.age = age       # 인스턴스 변수 생성 (Java처럼 미리 선언할 필요 없음!)

    # toString() — print()나 str()에서 호출됨
    def __str__(self) -> str:
        return f"Person(name={self.name}, age={self.age})"

    # equals() — == 연산자에서 호출됨
    def __eq__(self, other) -> bool:
        if not isinstance(other, Person):
            return False
        return self.name == other.name and self.age == other.age

    # 일반 메서드
    def greet(self) -> str:
        return f"안녕하세요, {self.name}입니다!"


p1 = Person("홍길동", 25)    # Java: new Person("홍길동", 25) — new 키워드 없음!
p2 = Person("홍길동", 25)

print(p1)                      # __str__ 호출
print(p1.greet())              # 메서드 호출 (self는 자동 전달)
print(f"p1 == p2: {p1 == p2}") # __eq__ 호출 → True


# ----------------------------------------
# 2. 접근 제어 — Java와 가장 큰 차이!
# ----------------------------------------
# Java는 public, private, protected, default 4가지 접근 제어자가 있지만,
# 파이썬은 "진정한 private"이 없습니다!
#
# 파이썬의 접근 제어는 "관례(Convention)"로 구분합니다:
#   self.name       → public (그냥 변수)
#   self._name      → protected (관례상 외부에서 접근하지 말 것)
#   self.__name     → private (Name Mangling: _클래스명__name으로 변환됨)
#
# 💡 파이썬의 철학: "We're all consenting adults here"
#   (우리는 모두 성인이니까, 약속을 지키자는 의미)
#   → 강제하지 않지만, _로 시작하면 "내부용"이라는 의미로 존중해야 합니다.
print("\n=== 접근 제어 ===")


class BankAccount:
    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner              # public — 외부 접근 자유
        self._bank_name = "파이썬은행"    # protected — 접근 가능하지만 "하지 마세요"
        self.__balance = balance         # private — Name Mangling으로 숨겨짐

    def deposit(self, amount: float):
        """입금"""
        if amount <= 0:
            raise ValueError("입금액은 양수여야 합니다")
        self.__balance += amount

    def withdraw(self, amount: float):
        """출금"""
        if amount > self.__balance:
            raise ValueError("잔액 부족")
        self.__balance -= amount

    def get_balance(self) -> float:
        """잔액 조회"""
        return self.__balance

    def __str__(self) -> str:
        return f"[{self.owner}] 잔액: {self.__balance:,}원"


account = BankAccount("홍길동", 10000)
account.deposit(5000)
print(account)
print(f"잔액 조회: {account.get_balance():,}원")

# account.__balance             # ❌ AttributeError! (Name Mangling으로 숨겨짐)
# account._BankAccount__balance # ⚠️ 사실 이렇게 접근 "가능"하지만, 절대 하지 마세요!


# ----------------------------------------
# 3. 프로퍼티 (Property) — Java의 Getter/Setter
# ----------------------------------------
# Java에서는 private 필드 + getter/setter 메서드가 관례이지만,
# 파이썬에서는 @property 데코레이터를 사용합니다.
#
# 장점: 마치 변수처럼 접근하면서도 내부 로직을 넣을 수 있음!
#   temp.celsius       ← 변수처럼 읽기 (내부적으로 getter 실행)
#   temp.celsius = 100 ← 변수처럼 쓰기 (내부적으로 setter 실행)
#
# 💡 파이썬 스타일 가이드:
#   처음에는 그냥 public 속성으로 만들고,
#   나중에 검증 로직이 필요해지면 @property로 전환하세요.
#   외부 코드를 수정할 필요 없이 전환 가능! (Java보다 유연)
print("\n=== 프로퍼티 ===")


class Temperature:
    def __init__(self, celsius: float):
        self._celsius = celsius

    # Java의 getCelsius() 역할
    @property
    def celsius(self) -> float:
        """섭씨 온도를 반환합니다."""
        return self._celsius

    # Java의 setCelsius(value) 역할
    @celsius.setter
    def celsius(self, value: float):
        """섭씨 온도를 설정합니다. 절대영도 이하 방지."""
        if value < -273.15:
            raise ValueError("절대영도 이하 불가")
        self._celsius = value

    # 읽기 전용 프로퍼티 (setter 없음!)
    @property
    def fahrenheit(self) -> float:
        """화씨 온도를 반환합니다 (읽기 전용)."""
        return self._celsius * 9/5 + 32


temp = Temperature(36.5)
print(f"섭씨: {temp.celsius}°C")          # getter처럼 동작 (함수 호출이 아닌 속성 접근!)
print(f"화씨: {temp.fahrenheit}°F")       # 읽기 전용

temp.celsius = 100                         # setter처럼 동작
print(f"변경 후: {temp.celsius}°C = {temp.fahrenheit}°F")

# temp.fahrenheit = 200                    # ❌ AttributeError! (setter가 없으므로)


# ----------------------------------------
# 4. 상속 (Inheritance)
# ----------------------------------------
# Java: class Dog extends Animal { ... }
# Python: class Dog(Animal): ...
#
# 차이점:
#   - extends 키워드 대신 괄호()에 부모 클래스 지정
#   - super() 호출이 더 간단 (Java: super(name, sound))
#   - 다중 상속 가능! (Java는 인터페이스로만 가능)
print("\n=== 상속 ===")


class Animal:
    def __init__(self, name: str, sound: str):
        self.name = name
        self.sound = sound

    def speak(self) -> str:
        return f"{self.name}: {self.sound}!"

    def __str__(self) -> str:
        return f"Animal({self.name})"


class Dog(Animal):  # Animal을 상속
    def __init__(self, name: str):
        super().__init__(name, "멍멍")    # 부모 생성자 호출

    def fetch(self) -> str:                # 자식만의 메서드
        return f"{self.name}가 공을 물어옵니다!"


class Cat(Animal):
    def __init__(self, name: str):
        super().__init__(name, "야옹")

    def purr(self) -> str:
        return f"{self.name}가 그르릉..."


dog = Dog("바둑이")
cat = Cat("나비")

print(dog.speak())       # 부모(Animal)의 메서드 사용
print(dog.fetch())       # 자식(Dog)만의 메서드
print(cat.speak())
print(cat.purr())

# isinstance — Java의 instanceof
print(f"\ndog은 Animal인가? {isinstance(dog, Animal)}")  # True
print(f"dog은 Dog인가? {isinstance(dog, Dog)}")           # True
print(f"dog은 Cat인가? {isinstance(dog, Cat)}")           # False


# ----------------------------------------
# 5. 추상 클래스 — Java의 abstract class / interface
# ----------------------------------------
# abc 모듈의 ABC와 @abstractmethod를 사용합니다.
# 추상 메서드를 구현하지 않으면 인스턴스 생성 시 TypeError!
#
# Java: public abstract class Shape { abstract double area(); }
# Python: class Shape(ABC): @abstractmethod def area(self): ...
#
# 💡 파이썬은 "덕 타이핑(Duck Typing)"이 기본 철학이라
#   추상 클래스를 강제하지 않아도 됩니다.
#   "오리처럼 걷고 꽥꽥거리면, 오리다" → 타입보다 행동이 중요!
#   하지만 대규모 프로젝트에서는 ABC를 사용하는 것을 추천합니다.
print("\n=== 추상 클래스 ===")

from abc import ABC, abstractmethod


class Shape(ABC):
    """도형 추상 클래스 — 모든 도형은 area()와 perimeter()를 구현해야 함"""

    @abstractmethod
    def area(self) -> float:
        """넓이를 반환합니다."""
        pass

    @abstractmethod
    def perimeter(self) -> float:
        """둘레를 반환합니다."""
        pass


class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        import math
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        import math
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


# shape = Shape()  # ❌ TypeError! 추상 클래스는 인스턴스화 불가

shapes: list[Shape] = [Circle(5), Rectangle(3, 4)]
for shape in shapes:
    name = shape.__class__.__name__   # 클래스 이름 가져오기
    print(f"  {name}: 넓이={shape.area():.1f}, 둘레={shape.perimeter():.1f}")


# ----------------------------------------
# 6. 데이터클래스 — Java의 Record와 비슷!
# ----------------------------------------
# @dataclass 데코레이터를 붙이면 __init__, __str__, __eq__, __repr__을
# 자동으로 생성해줍니다. 보일러플레이트 코드 제거!
#
# Java 16+:  public record UserDto(String name, int age, String email) {}
# Python:    @dataclass class UserDto: name: str; age: int; email: str
#
# 차이점:
#   - Java Record는 기본적으로 불변(final)
#   - 파이썬 @dataclass는 기본적으로 가변 (frozen=True로 불변 설정)
print("\n=== 데이터클래스 ===")

from dataclasses import dataclass, field


@dataclass
class UserDto:
    name: str
    age: int
    email: str


user = UserDto("홍길동", 25, "hong@test.com")
print(user)  # UserDto(name='홍길동', age=25, email='hong@test.com') — __str__ 자동 생성!

user2 = UserDto("홍길동", 25, "hong@test.com")
print(f"같은 유저? {user == user2}")  # True — __eq__ 자동 생성!

# 📌 불변 데이터클래스 (Java Record처럼)
@dataclass(frozen=True)
class Point:
    x: float
    y: float

point = Point(1.0, 2.0)
# point.x = 3.0  # ❌ FrozenInstanceError! (frozen=True이므로 수정 불가)
print(f"Point: {point}")

# 📌 기본값과 팩토리 함수
@dataclass
class Config:
    host: str = "localhost"
    port: int = 8080
    tags: list = field(default_factory=list)   # 가변 기본값은 field() 사용!
    # tags: list = []  ← ❌ 이렇게 쓰면 모든 인스턴스가 같은 리스트를 공유!

config = Config()
print(f"Config: {config}")


# ----------------------------------------
# 7. 클래스 변수 vs 인스턴스 변수
# ----------------------------------------
# Java의 static 필드 = Python의 클래스 변수
# Java의 인스턴스 필드 = Python의 인스턴스 변수 (self.xxx)
print("\n=== 클래스 변수 vs 인스턴스 변수 ===")


class Counter:
    count = 0          # 클래스 변수 (Java의 static int count = 0)

    def __init__(self, name: str):
        self.name = name         # 인스턴스 변수
        Counter.count += 1       # 클래스 변수 접근

    @classmethod                  # Java의 static 메서드와 비슷
    def get_count(cls) -> int:
        return cls.count

    @staticmethod                 # 진짜 static 메서드 (self도 cls도 없음)
    def validate_name(name: str) -> bool:
        return len(name) > 0


c1 = Counter("A")
c2 = Counter("B")
c3 = Counter("C")
print(f"생성된 Counter 수: {Counter.get_count()}")   # 3 (클래스 메서드)
print(f"이름 유효? {Counter.validate_name('test')}")  # True (스태틱 메서드)


# ----------------------------------------
# 🏋️ 연습 문제
# ----------------------------------------

# Q1. Stack 클래스를 만드세요 (push, pop, peek, is_empty, size)
# 힌트: 내부적으로 리스트를 사용하세요 (self._items = [])
# class Stack:
#     def __init__(self):
#         self._items = []
#     def push(self, item): ???
#     def pop(self): ???
#     def peek(self): ???
#     def is_empty(self) -> bool: ???
#     def size(self) -> int: ???

# Q2. Shape 추상 클래스를 상속받아 Triangle 클래스를 만드세요
# 힌트: 삼각형 넓이 = 밑변 * 높이 / 2
# class Triangle(Shape):
#     ???

# Q3. 도서 관리용 Book 데이터클래스를 만드세요
# @dataclass
# class Book:
#     title: str
#     author: str
#     price: int
#     isbn: str
