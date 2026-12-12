animal = ["Cat", "Dog", "Lion", "Tiger", "Elephant", "Bear", "Fox", "Wolf", "Lion", "Tiger", "Elephant", "Bear", "Fox", "Wolf"]


# print(animal[0:10:2])

conrdinates = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

print(conrdinates[0:10:2])


human = {
    "name": "Ghayoor",
    "age": 25,
    "city": "Karachi"
}

# print(human.get("name"))

human.update({"age": 26})
# print(human)

a = {1,2,3}
b = {3,4,5}

a | b  # Union: {1, 2, 3, 4}
a & b  # Intersection: {2, 3}
a - b  # Difference: {1}
a ^ b  # Symmetric difference: {1, 4}


# def fibonacci(n):
#     if n <= 0:
#         return []
#     elif n == 1:
#         return [0]
#     else:
#         fib = [0, 1]
#         while len(fib) < n:
#             fib.append(fib[-1] + fib[-2])
#         return fib

# print(fibonacci(10))


# def count_vowels(sentence):
#     vowels = "aeiouAEIOU"
#     count = 0
#     for char in sentence:
#         if char in vowels:
#             count += 1
#     return count

# print(count_vowels("Hello World"))


# def is_prime(num):
#     if num <= 1:
#         return False
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             return False
#     return True

# print(is_prime(11))


# def factorial(n):
#     if n == 0:
#         return 1
#     else:
#         return n * factorial(n-1)

# print(factorial(5))


# def reverse_string(s):
#     return s[::-1]

# print(reverse_string("Hello"))


# comprehensions
# [expression for item in iterable]
# [expression for item in iterable if condition]
numbers = [1,2,3,4,5,5,4,3,2,1]

result = [n * 2 for n in numbers]

# print(result)

# [expression for item in iterable if condition]
result = [n for n in numbers if n % 2 == 0]

print(result)

result = [n ** 2 for n in numbers if n % 2 == 0]

print(result)

words = ["python", "javascript", "ai"]

result = {word: len(word) for word in words}


def add(
    a: int,
    b: int
) -> int:
    return a + b


def sub(a: int, b: int) -> int:
    return a - b


def mul(a: int, b: int) -> int:
    return a * b


def div(a: int, b: int) -> int:
    return a / b


def power(a: int, b: int) -> int:
    return a ** b


def mod(a: int, b: int) -> int:
    return a % b


def power(a: int, b: int) -> int:
    return a ** b


def power(a: int, b: int) -> int:
    return a ** b


name: str = "Alex"
age: int = 25
price: float = 99.99
active: bool = True

numbers: list[int] = [1, 2, 3]

scores: dict[str, float] = {
    "accuracy": 0.95
}

email: str | None = None


def train_model(
    epochs: int = 10,
    learning_rate: float = 0.001,
    batch_size: int = 32
):
    print(epochs, learning_rate, batch_size)


train_model(
    batch_size=64,
    epochs=20
)

square = lambda n: n ** 2

models = [
    {"name": "Model A", "accuracy": 0.85},
    {"name": "Model B", "accuracy": 0.96},
    {"name": "Model C", "accuracy": 0.91}
]

ranked = sorted(models, key=lambda m: m["accuracy"], reverse=True)
models = [
    {
        "name": "Model A",
        "accuracy": 0.85,
        "latency": 120
    },
    {
        "name": "Model B",
        "accuracy": 0.95,
        "latency": 200
    },
    {
        "name": "Model C",
        "accuracy": 0.92,
        "latency": 80
    },
    {
        "name": "Model D",
        "accuracy": 0.78,
        "latency": 60
    }
]

elite = sorted(
    models,
    key=lambda m: m["accuracy"] / m["latency"],
    reverse=True
)[:2]

print(elite)


class Animal:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def speak(self):
        print("Generic animal sound")

#Create and print

animal1 = Animal("Fluffy", 5)
animal2 = Animal("Buddy", 3)

print(f"{animal1.name} is {animal1.age} years old")
print(f"{animal2.name} is {animal2.age} years old")