from abc import ABC, abstractmethod


def fizzbuzz(n):
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)  # question 1


def count_vowels(s):
    vowels = "aeiou"
    count = 0
    s_clean = s.lower()

    for char in s_clean:
        if char in vowels:
            count += 1

    return count  # question 2


def is_palindrome(s):
    cleaned = s.replace(" ", "").lower()
    return cleaned == cleaned[::-1]  # question 3


def find_duplicates(lst):
    counts = {}
    for num in lst:
        counts[num] = counts.get(num, 0) + 1

    duplicates = []
    for num, count in counts.items():
        if count > 1:
            duplicates.append(num)

    return duplicates  # question 4


def word_frequency(text):
    # Clean text
    text = text.lower()
    for p in ".,!?":
        text = text.replace(p, "")

    words = text.split()
    freq = {}

    for word in words:
        freq[word] = freq.get(word, 0) + 1

    return freq  # question 5


def group_anagrams(words):
    groups = {}

    for word in words:
        # Sort letters to form key
        key = "".join(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)

    return list(groups.values())  # question 6


def read_numbers(filename):
    numbers = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                cleaned_line = line.strip()
                if cleaned_line:  # ignore empty lines
                    try:
                        numbers.append(int(cleaned_line))
                    except ValueError:
                        print(
                            f"Warning: Skipping invalid line '{cleaned_line}'")
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        return []

    return numbers  # question 7


class BankAccount:
    def __init__(self, owner: str, initial_balance: float = 0):
        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.owner = owner
        self._balance = initial_balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount

    def __str__(self):
        # question 8
        return f"BankAccount(owner={self.owner}, balance={self._balance})"

    class Student:
        def __init__(self, name: str):
            self.name = name
            self.grades = {}

    def add_grade(self, subject: str, score: float):
        self.grades[subject] = score

    def average(self):
        if not self.grades:
            return 0.0
        return sum(self.grades.values()) / len(self.grades)

    def highest(self):
        if not self.grades:
            return None
        best_subject = max(self.grades, key=self.grades.get)
        return (best_subject, self.grades[best_subject])

    def __repr__(self):
        # question 9
        return f"Student(name='{self.name}', grades={len(self.grades)})"

    from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    def describe(self):
        print(f"I am a {self.__class__.__name__} with area {self.area():.2f}")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * (self.radius ** 2)


class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


def total_area(shapes):
    return sum(shape.area() for shape in shapes)  # question 10


class Employee(ABC):
    def __init__(self, name: str, base_salary: float = 0):
        self.name = name
        self.base_salary = base_salary

    @abstractmethod
    def pay(self):
        pass


class FullTimeEmployee(Employee):
    def pay(self):
        return self.base_salary


class PartTimeEmployee(Employee):
    def __init__(self, name: str, hourly_rate: float, hours_worked: float):
        super().__init__(name, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def pay(self):
        return self.hourly_rate * self.hours_worked


class ContractEmployee(Employee):
    def __init__(self, name: str, base_salary: float, bonus: float):
        super().__init__(name, base_salary)
        self.bonus = bonus

    def pay(self):
        return self.base_salary + self.bonus


def print_payroll(employees):
    for emp in employees:
        print(f"Employee: {emp.name} | Pay: ${emp.pay():.2f}")  # question 11

        from abc import ABC, abstractmethod


class NotificationChannel(ABC):
    @abstractmethod
    def send(self, message: str):
        pass


class EmailChannel(NotificationChannel):
    def __init__(self, smtp_server):
        self.smtp_server = smtp_server

    def send(self, message: str):
        print(f"Email sent via {self.smtp_server}: {message}")


class SMSChannel(NotificationChannel):
    def __init__(self, phone_number):
        self.phone_number = phone_number

    def send(self, message: str):
        print(f"SMS sent to {self.phone_number}: {message}")


class NotificationService:
    def __init__(self):
        self.channels = []

    def add_channel(self, channel: NotificationChannel):
        self.channels.append(channel)

    def notify_all(self, message: str):
        for channel in self.channels:
            channel.send(message)  # question 12

            class Logger:
                _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Logger, cls).__new__(cls)
            cls._instance.logs = []
        return cls._instance

    def log(self, level: str, message: str):
        self.logs.append(f"[{level.upper()}] {message}")

    def get_logs(self):
        return self.logs  # question 13

    def is_valid(self, s: str) -> bool:
        stack = []
        mapping = {")": "(", "}": "{", "]": "["}

        for char in s:
            if char in mapping.values():
                stack.append(char)
            elif char in mapping:
                if not stack or stack[-1] != mapping[char]:
                    return False
                stack.pop()

        return len(stack) == 0  # question 14


def two_sum(nums, target):
    seen = {}  # value -> index

    for i, num in enumerate(nums):
        diff = target - num
        if diff in seen:
            return [seen[diff], i]
        seen[num] = i

    return []  # question 15
