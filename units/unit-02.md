# Unit 2: Classes, Iterators, Generators, Functions and Modules

## Learning objectives
By the end of this unit you will be able to:

1. Explain the terms class, object, attribute, method and `self`, and why every Python 3 class is a new-style class. *(Understand)*
2. Write classes with `__init__`, instance and class attributes, and instance methods. *(Apply)*
3. Extend classes by inheritance, overriding and `super()`, and use polymorphism and duck typing. *(Apply, Analyse)*
4. Use the exception class hierarchy and define a custom exception class. *(Understand, Apply)*
5. Build iterators and generators, and choose between them. *(Apply, Evaluate)*
6. Design functions with keyword-only parameters, `*args` and `**kwargs`. *(Apply)*
7. Predict which variable a name refers to, using LEGB, `global` and `nonlocal`. *(Analyse)*
8. Create a module and import it in different ways. *(Create)*

## Before you start
You should already know:

- Functions: `def`, parameters, `return`, default values, a first look at `*args`, `**kwargs` and scope (Python I, Unit 5).
- Lists and aliasing (Python I, Unit 5); dictionaries (Python I, Unit 6).
- Methods, f-strings, tracebacks, iterables and the `for` loop (Unit 1).

::: check
1. In `"momo".upper()`, what is `"momo"` and what is `upper`?
2. What does a function return if it has no `return` statement?
3. After `a = [1, 2]`, `b = a`, `b.append(3)`, what is `a`? Why?
:::

## The big picture
The canteen program from Unit 1 is growing. It now has prices, stock, customers with prepaid balances, and three ways to pay. The data sits in many lists and dictionaries, and the functions that change it are scattered over one long file. One wrong change breaks something far away.

This unit gives you tools to organise such a program. A **class** keeps data together with the functions that work on it. **Inheritance** and **polymorphism** let you extend a class without copying it. **Iterators** and **generators** deliver data one item at a time. **Functions** and **modules** divide the code into parts you can test and reuse. The windows of Unit 5 and the threads of Unit 8 are built from classes too.

Classes are new to you, so read topics 2.1 to 2.6 slowly and type every example yourself.

```mermaid
%% caption: Figure 2.1 — Concept map of Unit 2
mindmap
  root((Unit 2))
    Classes
      Creating classes
      Instance methods
      Inheritance
      Polymorphism
      Exception classes
    One item at a time
      Iterators
      Generators
    Functions
      Parameters
      Variable arguments
      Scope
    Modules
```

## 2.1 Classes in Python
A canteen item has a name, a price and a stock count. With three separate lists for 50 items, deleting from one list and forgetting another gives momo the price of tea. How can the data of one item stay together, with the actions that belong to it?

::: definition
A **class** is a blueprint (a plan) that describes a kind of thing: what data it has and what it can do.

An **object**, also called an **instance**, is one actual thing made from a class.

An **attribute** is a piece of data that belongs to an object, such as a price. A **method** is a function that belongs to an object, such as "sell one plate".

**Object-oriented programming (OOP)** is a way of writing programs as objects that hold data and methods together.
:::

In plain words: a class is the design of a form; each filled-in form is an object. One design, many forms, each with its own answers.

```mermaid
%% caption: Figure 2.2 — One class, two objects, each with its own data
flowchart LR
  C["class Item<br/>data: name, price, stock<br/>action: sell"] --> A["object 1<br/>momo, 180, 40"]
  C --> B["object 2<br/>tea, 35, 100"]
```

You have used classes since your first program. `type()` shows the class of a value:

```python
>>> type("momo")
<class 'str'>
>>> type([180, 35])
<class 'list'>
>>> "momo".upper()
'MOMO'
```

`str` is a class, `"momo"` is an object of it, and `upper()` is one of its methods. In Python **every value is an object**. Now you will make classes of your own.

| Criterion | Procedural style (Python I) | Object-oriented style |
|---|---|---|
| Program is divided into | functions | classes and objects |
| Data | passed from function to function | kept inside objects |
| Good for | short scripts, one calculation | larger programs with many similar things |

Books describe OOP by four ideas:

| Idea | Meaning | Topic |
|---|---|---|
| **Encapsulation** | keep data and its methods together, and change the data only through the methods | 2.4 |
| **Abstraction** | use an object by what it does, without knowing how it works inside | 2.4 |
| **Inheritance** | build a new class from an existing one | 2.5 |
| **Polymorphism** | the same call works on different kinds of objects | 2.6 |

::: {.example title="From a description to a class design"}
"The library has books. Each book has a title and a number of copies. A student can borrow a copy or return one."

1. **Find the thing described:** a book. That is the class: `Book`.
2. **Find its data (nouns):** title, copies. These become attributes.
3. **Find its actions (verbs):** borrow, return. These become methods.
4. **Check with two objects:** "Muna Madan, 2 copies" and "Learning Python, 3 copies" have the same attributes with different values. So one class and two objects is right.
:::

::: try
Design a class for this: "A bus has a route and a number of seats. Passengers can book seats, and the conductor can ask how many are free." Step 1: the class is `Bus`. List its attributes and methods.
:::

::: misconception
"A class and an object are the same thing." They look alike because we say "the book class" and "a book". But the class is only the plan. `Book` has no title; each `Book` *object* has one.
:::

::: keyidea
A class is the plan; an object is one thing built from it, with its own data and the methods of its class.
:::

::: check
1. In `marks = [70, 80]`, name the class, the object and one method you could call.
2. A college has 500 students. How many `Student` classes and how many `Student` objects does its program need? Explain.
:::

## 2.2 New Style Classes
Old books and websites write `class Student(object):`, but these notes write `class Student:`. Which is right?

::: definition
A **base class** is a class that another class is built from (topic 2.5 explains how).

A **new-style class** is a class that has the built-in class `object` as its base, directly or through other classes. An **old-style class** (Python 2 only) was a class without `object` as its base.
:::

Early Python had two separate systems: built-in types such as `str`, and classes written by programmers. Python 2.2 joined them with new-style classes, but you had to ask for one by writing `(object)`. Python 3 removed old-style classes. Now **every class is new-style**, with or without `(object)`:

```python
>>> class Cup:
...     pass
...
>>> class Plate(object):
...     pass
...
>>> Cup.__bases__, Plate.__bases__
((<class 'object'>,), (<class 'object'>,))
>>> type(Cup())
<class '__main__.Cup'>
>>> isinstance(Cup(), object), isinstance("momo", object)
(True, True)
```

- `pass` fills an empty class body. `Cup()` creates an object of the class.
- `__bases__` holds the base classes of a class. Both have `object`, so the two styles mean the same.
- `__main__` is the name of the program you are running (topic 2.14).
- **`isinstance(x, C)`** is True if `x` is an object of class `C`, or of a class built from `C`.

```mermaid
%% caption: Figure 2.3 — In Python 3 every class comes from object
flowchart TD
  O[object] --> S[str]
  O --> L[list]
  O --> C[Cup]
  O --> P[Plate]
```

Here an arrow goes from a base class to a class built from it.

| Criterion | Old-style (Python 2 only) | New-style |
|---|---|---|
| Written in Python 2 as | `class A:` | `class A(object):` |
| Written in Python 3 as | does not exist | `class A:` |
| Base class `object` | no | yes |
| Built-in types and your classes | two separate systems | one system |
| `super()` (topic 2.5) | does not work | works |

::: misconception
"Without `(object)`, my class is old-style." That was true in Python 2, so many websites still say it. In Python 3, `class Cup:` and `class Cup(object):` are the same. Write the short form.
:::

::: keyidea
In Python 3 every class is a new-style class, because every class has `object` at its root.
:::

::: check
1. What does `isinstance(5, object)` give, and why?
2. You find `class Bill(object):` in an old program. Must you change it for Python 3? Explain.
:::

## 2.3 Creating Classes
The design of `Book` is ready: a title and a number of copies. How do you write it in Python, and how does each new book get its own values?

::: definition
The **`class` statement** creates a class: `class Name:` followed by an indented body.

**`__init__`** is a special method that Python calls automatically when an object is created. It gives the new object its first attributes. (Say "dunder init": **d**ouble **under**score.)

**`self`** is the first parameter of a method. It refers to the object the method is working on.

An **instance attribute** belongs to one object (`self.title = ...`). A **class attribute** is written directly in the class body and is shared by all objects of the class.
:::

```python
# book.py - a first class
class Book:
    """One title in the college library."""
    fine_per_day = 5                 # class attribute: shared

    def __init__(self, title, copies=1):
        self.title = title           # instance attributes: one set per book
        self.copies = copies

b1 = Book("Learning Python", 3)
b2 = Book("Muna Madan")              # copies uses its default, 1
print(b1.title, b1.copies)
print(b2.title, b2.copies)
b1.copies = b1.copies - 1            # change one object only
print(b1.copies, b2.copies)
print(b1.fine_per_day, b2.fine_per_day)
```

```text
Learning Python 3
Muna Madan 1
2 1
5 5
```

Class names use capital letters for each word, such as `Book` or `BusTicket` (PEP 8). A dot reads or changes an attribute: `b1.copies`.

### What happens when you write Book("Learning Python", 3)
1. Python creates a new, empty `Book` object.
2. Python calls `__init__` with that object as `self`, then your arguments: `title` and `copies`.
3. `self.title = title` stores the value **in the object**. The plain name `title` is a local variable and disappears when `__init__` ends.
4. The finished object is given back, and `b1` refers to it.

```mermaid
%% caption: Figure 2.4 — Creating an object
flowchart LR
  A["Book('Learning Python', 3)"] --> B[New empty object]
  B --> C["__init__ runs<br/>self = the new object"]
  C --> D["title and copies stored"]
  D --> E["b1 refers to it"]
```

You never pass `self` yourself. You give two values; Python adds the object. If a needed value is missing, or an attribute does not exist, you get a clear error:

```python
>>> class Book:
...     def __init__(self, title):
...         self.title = title
...
>>> b = Book()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: Book.__init__() missing 1 required positional argument: 'title'
>>> b = Book("Muna Madan")
>>> b.author
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: 'Book' object has no attribute 'author'
```

### Instance attributes and class attributes
When you read `b1.fine_per_day`, Python looks **in the object first, then in its class**. When you assign `b1.fine_per_day = 2`, Python always writes **in the object**:

```python
>>> class Book:
...     fine_per_day = 5
...
>>> b1, b2 = Book(), Book()
>>> Book.fine_per_day = 10
>>> b1.fine_per_day, b2.fine_per_day
(10, 10)
>>> b1.fine_per_day = 2
>>> b1.fine_per_day, b2.fine_per_day, Book.fine_per_day
(2, 10, 10)
```

The first assignment changed the class, so both books saw it. The second created a new instance attribute in `b1`, which now hides the class attribute for `b1` only.

```mermaid
%% caption: Figure 2.5 — Reading b1.fine_per_day: object first, then class
flowchart LR
  A["b1.fine_per_day"] --> B{In the object?}
  B -->|yes| C[Use that value]
  B -->|no| D{In the class or its bases?}
  D -->|yes| E[Use the shared value]
  D -->|no| F[AttributeError]
```

| Criterion | Instance attribute | Class attribute |
|---|---|---|
| Created | with `self.name = ...`, usually in `__init__` | in the class body |
| Belongs to | one object | the class; shared by all objects |
| Changed with | `b1.copies = 2` | `Book.fine_per_day = 10` |
| Use it for | data that differs: title, copies | data common to all: a fine rate, a counter |

::: {.example title="Library members with automatic numbers"}
Each new member must get the next number: 1, 2, 3. The counter is common to all members, so it is a class attribute.

```python
# member.py - a class attribute as a counter
class Member:
    total = 0                        # shared counter

    def __init__(self, name):
        Member.total += 1            # change it through the class
        self.name = name
        self.number = Member.total   # this member's own number

for name in ["Sita", "Ram", "Gita"]:
    m = Member(name)
    print(m.number, m.name)
print("Members:", Member.total)
```

```text
1 Sita
2 Ram
3 Gita
Members: 3
```

1. **`Member.total += 1`** runs once per new object, because `__init__` runs once per object.
2. **`self.number`** keeps a copy of the count at that moment, so it does not change later.
3. **Why not `self.total += 1`?** It reads the class value but writes a new instance attribute. `Member.total` would stay 0, and so would every member's number.
:::

::: try
Write a class `MenuItem` with instance attributes `name` and `price`, and a class attribute `vat = 0.13`. Create momo (Rs 180) and tea (Rs 35), and print each name with its price including VAT, 2 decimals. Step 1: write the class body with `vat` first, then `__init__`. Step 2: the price with VAT is `item.price * (1 + item.vat)`.
:::

::: misconception
"A list written in the class body is each object's own list." It looks like a starting value, but it is **one list shared by all objects**:

```python
>>> class Order:
...     items = []
...
>>> a, b = Order(), Order()
>>> a.items.append("momo")
>>> b.items
['momo']
```

`append()` changes the shared list; it does not assign. Create the list in `__init__` with `self.items = []`, and each order gets a new one.
:::

::: keyidea
`__init__` stores each object's own data through `self`; names assigned in the class body are shared by every object.
:::

::: check
1. In `__init__`, what goes wrong if you write `title = title` instead of `self.title = title`?
2. `Book("Muna Madan")` gives one argument, but `__init__(self, title, copies=1)` has three parameters. Where do the other two values come from?
3. A canteen gives every `Customer` the same opening hours but a different balance. Which is a class attribute and which an instance attribute? Why?
:::

## 2.4 Instance Methods
Suppose anyone can write `wallet.balance = wallet.balance - 500`, even with Rs 100 left. The balance becomes negative and nobody notices. How can an object protect its own data?

::: definition
An **instance method** is a function defined inside a class that works on one object. Its first parameter is `self`, and it is called with a dot: `object.method(arguments)`.
:::

### What self really is
Start with a class that has one method. A call through an object is a short form of a call through the class:

```python
>>> class Cup:
...     def fill(self, drink):
...         self.drink = drink
...
>>> c = Cup()
>>> c.fill("tea")
>>> Cup.fill(c, "milk")
>>> c.drink
'milk'
```

`c.fill("tea")` means `Cup.fill(c, "tea")`: the object before the dot becomes `self`. The name `self` is only a custom, but always use it.

### __str__: how an object prints
A **special method** has two underscores on each side, and Python calls it for you. `__init__` runs when an object is created; **`__str__`** runs when `print()` or `str()` needs text, and it must *return* a string. Without it, `print(c)` shows only the class and a memory address, such as `<__main__.Cup object at 0x7f3a5c1d2b10>`. With it, the object prints as you choose:

```python
>>> class Cup:
...     def __init__(self, drink):
...         self.drink = drink
...     def __str__(self):
...         return f"a cup of {self.drink}"
...
>>> print(Cup("tea"))
a cup of tea
```

### A class with several methods

::: {.example title="A canteen wallet that cannot be overspent"}
```python
# wallet.py - data and the methods that protect it
class Wallet:
    """A prepaid canteen balance."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def pay(self, amount):
        """Take amount from the wallet; return True if it worked."""
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

    def buy(self, item, price):
        if self.pay(price):                 # one method calls another
            print(f"{self.owner} bought {item}")
        else:
            print(f"{self.owner} cannot afford {item}")

    def __str__(self):
        return f"{self.owner}: Rs {self.balance:,.2f}"

sita = Wallet("Sita", 200)
ram = Wallet("Ram")
sita.buy("momo", 180)
ram.buy("momo", 180)
ram.deposit(500)
ram.buy("momo", 180)
print(sita)
print(ram)
```

```text
Sita bought momo
Ram cannot afford momo
Ram bought momo
Sita: Rs 20.00
Ram: Rs 320.00
```

1. **`sita.buy("momo", 180)`**: Python runs `buy` with `self` = the object `sita`. So `self.owner` is `"Sita"`.
2. **`self.pay(price)`**: a method reaches another method of the same object through `self`.
3. **The rule lives in one place.** Every payment goes through `pay()`, so a purchase can never make the balance negative. This is *encapsulation*. The caller of `buy()` does not need to know how the check works; that is *abstraction*.
4. **One gap is left:** this wallet still accepts a negative amount, such as `deposit(-500)`. Topic 2.7 shows how to refuse it with `BadAmount`.
5. **`print(sita)`** calls `__str__` to get the text to show.
6. **Two objects, separate data:** Ram's deposit does not touch Sita's balance (200 − 180 = 20; 500 − 180 = 320).
:::

```mermaid
%% caption: Figure 2.6 — Calls made by sita.buy("momo", 180)
sequenceDiagram
  participant P as Program
  participant W as sita (Wallet)
  P->>W: buy("momo", 180)
  W->>W: pay(180)
  alt 180 > balance
    W-->>W: False
    W->>W: print "cannot afford"
  else enough money
    W-->>W: True, balance = 20
    W->>W: print "bought"
  end
  W-->>P: buy() ends
```

### "Private" attributes
Python does not stop anyone from writing `sita.balance = -999`. By custom, a name with one leading underscore, such as `self._balance`, means "internal: please use my methods instead". It is a request, not a lock. A name with **two** leading underscores, such as `self.__balance` in `Wallet`, is stored as `_Wallet__balance` (*name mangling*), which makes accidental use from outside harder.

### Other kinds of methods
This unit uses only instance methods. Two other kinds exist, each marked by a line above its `def`. A **class method** (`@classmethod`) receives the class, named `cls`, instead of an object. A **static method** (`@staticmethod`) receives neither.

::: try
Add a class `Bus` with `seats` and `booked = 0`. `free()` returns the free seats. `book(n)` books `n` seats and returns True, or returns False if too few are free. Make a bus with 30 seats, book 28, then try to book 5. Step 1: `free()` is `return self.seats - self.booked`. Step 2: in `book`, use `self.free()`.
:::

::: misconception
"The error says I gave 2 arguments, but I gave only 1." The object itself is the extra one. The programmer forgot `self` in the definition:

```python
>>> class Wallet:
...     def deposit(amount):
...         print(amount)
...
>>> Wallet().deposit(500)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: Wallet.deposit() takes 1 positional argument but 2 were given
```
:::

::: keyidea
In `obj.method(x)`, Python passes `obj` as `self`; inside the class, reach every attribute and every other method through `self`.
:::

::: check
1. Rewrite `ram.deposit(500)` as a call through the class.
2. Inside `pay()`, a student writes `balance -= amount`. Why does it fail?
3. Why is `sita.pay(50)` better than `sita.balance -= 50`?
:::

## 2.5 Inheritance
Students and teachers both have a name and a phone number, and both introduce themselves. Copying that code into two classes means correcting every mistake twice. How can two classes share it?

::: definition
**Inheritance** lets a new class take the attributes and methods of an existing class. The existing class is the **base class** (**parent**, superclass); the new one is the **derived class** (**child**, subclass).

**Method overriding** means a child class defines a method with the same name as one in its parent. For objects of the child, the child's version is used.

**`super()`** gives access to the parent's version of a method.
:::

Write the parent in brackets: `class Student(Person):`. The child has everything the parent has, can add more, and can override what does not fit.

The smallest example:

```python
>>> class Person:
...     def greet(self):
...         return "Namaste"
...
>>> class Student(Person):
...     pass
...
>>> Student().greet()
'Namaste'
```

`Student` has no code of its own, yet it can greet.

::: {.example title="People in a college"}
```python
# people.py - a parent class and two children
class Person:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone

    def introduce(self):
        return f"I am {self.name}"

    def contact(self):
        return f"{self.name}: {self.phone}"

class Student(Person):
    def __init__(self, name, phone, roll):
        super().__init__(name, phone)        # the parent stores name, phone
        self.roll = roll                     # the child adds roll

    def introduce(self):                     # override, but extend the parent
        return super().introduce() + f", roll {self.roll}"

class Teacher(Person):
    def introduce(self):                     # override completely
        return f"Namaste, I teach here. My name is {self.name}"

s = Student("Sita", "9841000001", 12)
t = Teacher("Hari", "9841000002")
print(s.introduce())
print(t.introduce())
print(s.contact())
print(t.contact())
print(isinstance(s, Person), isinstance(s, Teacher))
```

```text
I am Sita, roll 12
Namaste, I teach here. My name is Hari
Sita: 9841000001
Hari: 9841000002
True False
```

1. **`contact()`** is written once, in `Person`, and both children use it. That is the saving.
2. **`Student.__init__`** needs one more value. It lets the parent store the first two with `super().__init__(name, phone)`, then adds `roll`.
3. **`Teacher` has no `__init__`**, so it inherits the parent's: `Teacher("Hari", "98...")` works.
4. **`Student.introduce`** extends the parent's answer; **`Teacher.introduce`** replaces it.
5. **A student is a person**, so `isinstance(s, Person)` is True; a student is not a teacher.
:::

```mermaid
%% caption: Figure 2.7 — Student and Teacher inherit from Person
classDiagram
  Person <|-- Student
  Person <|-- Teacher
  class Person {
    name
    phone
    introduce()
    contact()
  }
  class Student {
    roll
    introduce()
  }
  class Teacher {
    introduce()
  }
```

The arrow points from the child to the parent. To find a method, Python looks in the object's class first, then goes up to the parent, and so on to `object`. So `s.introduce()` stops at `Student`, but `s.contact()` goes up to `Person`.

### When to inherit
Use inheritance for an **"is a"** relation: a student *is a* person. For a **"has a"** relation, store one object inside another: a student *has a* wallet, so write `self.wallet = Wallet(name)`.

### Types of inheritance

| Type | Shape | Example |
|---|---|---|
| Single | one child, one parent | `class Student(Person)` |
| Multilevel | parent, child, grandchild | `class Monitor(Student)`, where `Student` is a child of `Person` |
| Hierarchical | one parent, several children | `Student` and `Teacher` from `Person` |
| Multiple | one child, two or more parents | `class Assistant(Student, Teacher)` |
| Hybrid | a mixture of the above | all of these classes together |

With several parents, which method wins? Python makes one fixed search list, the **method resolution order (MRO)**: the class itself, then its parents from left to right, with a shared grandparent after all its children.

```python
>>> class Person: pass
...
>>> class Student(Person):
...     def role(self): return "student"
...
>>> class Teacher(Person):
...     def role(self): return "teacher"
...
>>> class Assistant(Student, Teacher): pass
...
>>> Assistant().role()
'student'
>>> [c.__name__ for c in Assistant.__mro__]
['Assistant', 'Student', 'Teacher', 'Person', 'object']
>>> issubclass(Assistant, Person)
True
```

`Student` comes before `Teacher` in the brackets, so its `role()` is found first. `c.__name__` is the name of a class, and **`issubclass(A, B)`** asks whether class `A` is built from class `B`. Multiple inheritance is hard to follow; use it rarely.

::: {.interactive file="method-lookup.html"}
In the `Assistant` example, put `pass` in place of the `role()` line of `Student`. Predict what `Assistant().role()` returns now, and write down the classes in the order in which Python looks at them. Then change the code on the page and step through the search.
:::

::: try
Write `SavingsWallet(Wallet)`, a child of `Wallet` (topic 2.4) that also stores an interest `rate` in percent and has a method `add_interest()`. Start with Rs 1,000 at 5% and print the object. Step 1: `def __init__(self, owner, balance, rate):`. Step 2: call the parent's `__init__` with `super()`. Finish it.
:::

::: misconception
"The parent's `__init__` always runs by itself." It does so only if the child has no `__init__`. A child's `__init__` **overrides** it, so you must call it:

```python
>>> class Person:
...     def __init__(self, name):
...         self.name = name
...
>>> class Student(Person):
...     def __init__(self, name, roll):
...         self.roll = roll
...
>>> Student("Sita", 12).name
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: 'Student' object has no attribute 'name'
```

The line `super().__init__(name)` is missing.
:::

::: keyidea
A child class inherits everything from its parent, overrides what must differ, and uses `super()` to reuse the parent's version.
:::

::: check
1. In `people.py`, which class's code runs for `t.contact()`, and how does Python find it?
2. "Is a" or "has a": a car and its engine; a savings account and an account? Which one should use inheritance?
3. What would `s.introduce()` print if `Student` did not define `introduce()`?
:::

## 2.6 Polymorphism
At the canteen you pay by cash, card or phone wallet. The cashier says one word, "Pay!", and each method does it differently. Can one line of code work for all three?

::: definition
**Polymorphism** ("many forms") means the same call or operator works on objects of different classes, and each class responds in its own way.

**Duck typing** means Python does not check the class of an object; it checks only that the object has the method you call. ("If it walks like a duck and quacks like a duck, it is a duck.")
:::

You have met it already: `len("momo")` counts characters and `len([1, 2])` counts items; `2 + 3` adds but `"2" + "3"` joins.

::: {.example title="One checkout loop, many ways to pay"}
Example charges: a card adds 2%, a phone wallet adds Rs 5, cash adds nothing.

```python
# payments.py - overriding and duck typing
class Payment:                      # the general parent
    name = "Payment"
    def fee(self, amount):
        return 0

class Cash(Payment):                # inherits fee()
    name = "Cash"

class Card(Payment):
    name = "Card"
    def fee(self, amount):
        return amount * 0.02

class PhoneWallet(Payment):
    name = "Phone wallet"
    def fee(self, amount):
        return 5

class Coupon:                       # not a child of Payment
    name = "Coupon"
    def fee(self, amount):
        return -50

def checkout(method, amount):
    print(f"{method.name:<13}Rs {amount + method.fee(amount):.2f}")

for method in [Cash(), Card(), PhoneWallet(), Coupon()]:
    checkout(method, 500)
```

```text
Cash         Rs 500.00
Card         Rs 510.00
Phone wallet Rs 505.00
Coupon       Rs 450.00
```

1. **`method.fee(amount)`** is one line, but the class decides which `fee` runs; `Cash` uses the one it inherits. Python chooses by the class of the object, at run time.
2. **No `if` chain:** `checkout()` never asks "are you a card?". To add a new payment method, write one new class; `checkout()` does not change.
3. **`Coupon` is not a `Payment`**, yet it works, because it has `name` and `fee()`. This is duck typing.
:::

```mermaid
%% caption: Figure 2.8 — The object's class decides which fee() runs
flowchart LR
  A["method.fee(500)"] --> B{Class of method?}
  B -->|Cash| C["0"]
  B -->|Card| D["500 x 0.02 = 10"]
  B -->|PhoneWallet| E["5"]
  B -->|Coupon| F["-50"]
```

### Operator overloading
**Operator overloading** means giving an operator such as `+` or `==` a meaning for your own class. Each operator, and some built-in functions such as `len()` and `print()`, calls a special method:

| You write | Python calls | Purpose |
|---|---|---|
| `a + b` | `a.__add__(b)` | add |
| `a == b` | `a.__eq__(b)` | equal? |
| `len(a)` | `a.__len__()` | length |
| `print(a)` | `a.__str__()` | text |

```python
# money.py - make + and == work for our own class
class Money:
    def __init__(self, rupees, paisa=0):
        total = rupees * 100 + paisa
        self.rupees = total // 100
        self.paisa = total % 100

    def __add__(self, other):
        return Money(self.rupees + other.rupees, self.paisa + other.paisa)

    def __eq__(self, other):
        return self.rupees == other.rupees and self.paisa == other.paisa

    def __str__(self):
        return f"Rs {self.rupees}.{self.paisa:02d}"

momo = Money(180, 75)
tea = Money(35, 50)
print(momo + tea)
print(Money(1, 50) == Money(0, 150))
```

```text
Rs 216.25
True
```

In `momo + tea`, `self` is `momo` and `other` is `tea`. The result is a new `Money`: 75 + 50 = 125 paisa is Rs 1.25. Without `__eq__`, two different objects are never equal, even with the same data, because the default `==` asks "the same object?".

| Criterion | Overriding | Operator overloading | Duck typing |
|---|---|---|---|
| Needs inheritance? | yes | no | no |
| What you write | the parent's method again in the child | a special method such as `__add__` | a method with the expected name |

::: try
Write classes `Circle` (attribute `r`, area 3.14 × r × r) and `Rectangle` (attributes `l` and `b`), each with a method `area()`. Print the total area of one circle with r = 10 and one rectangle 4 by 5, using one loop. Step 1: write both classes; no parent is needed. Step 2: `for shape in [Circle(10), Rectangle(4, 5)]:`.
:::

::: misconception
"I can write two methods with the same name and different parameters, and Python picks the right one." That is *method overloading*, and it works in Java. In Python the second definition simply replaces the first:

```python
>>> class Bill:
...     def total(self, a): return a
...     def total(self, a, b): return a + b
...
>>> Bill().total(180)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: Bill.total() missing 1 required positional argument: 'b'
```

Use one method with a default value (`b=0`) or with `*args` (topic 2.12).
:::

::: keyidea
Polymorphism lets one call work on many classes: each object answers with its own version, and Python cares only that the method exists.
:::

::: check
1. What happens if you pass the string `"cash"` to `checkout("cash", 500)`? Explain with duck typing.
2. You add a `BankTransfer` payment with a fee of Rs 10. What must you write, and what must you change in `checkout()`?
3. Which special method must a class `Playlist` define so that `len(playlist)` works?
:::

## 2.7 Exception Classes & Custom Exceptions
In topic 2.4, `pay()` returned False when the money was too little. But a caller who ignores the answer still hands over the momo. A failed `int("abc")` cannot be ignored: it stops the program. How do you give your own errors that power?

::: definition
An **exception** is an object that Python creates when an error happens while the program runs. Its class tells you the kind of error, such as `ValueError`.

To **raise** an exception is to signal the error: normal flow stops. You can do it yourself with `raise SomeError("message")`.

A **custom exception** is an exception class that you write by inheriting from `Exception`.
:::

The names at the end of a traceback, such as `TypeError` and `ValueError`, are **classes**, and they form a family tree built by inheritance.

```mermaid
%% caption: Figure 2.9 — Part of the exception class hierarchy
flowchart LR
  O[object] --> B[BaseException]
  B ---> K[KeyboardInterrupt]
  B --> E[Exception]
  E --> A[ArithmeticError] --> Z[ZeroDivisionError]
  E --> L[LookupError]
  L --> I[IndexError]
  L --> KE[KeyError]
  E --> V[ValueError]
  E --> T[TypeError]
  E --> OS[OSError] --> F[FileNotFoundError]
  E --> N[NameError] --> U[UnboundLocalError]
```

Here the arrows go from parent to child. `Exception` is the parent of nearly all errors a program can deal with. `KeyboardInterrupt` (Ctrl+C) sits outside it, so that code which handles ordinary errors does not block Ctrl+C.

### Why the tree matters: a parent catches its children
To **catch** an exception means to deal with it so the program continues. Here is the smallest form; Unit 3 teaches it fully. If a line in the **`try`** block raises an exception, Python jumps to the **`except`** block, provided the exception **is an object of the class named there**. By inheritance, that includes every child class.

```python
# lookup.py - LookupError catches both of its children
menu = {"momo": 180}
queue = ["Sita", "Ram"]

try:
    print(menu["pizza"])
except LookupError as e:             # e is the exception object
    print("Caught", type(e).__name__)

try:
    print(queue[5])
except LookupError as e:
    print("Caught", type(e).__name__, "-", e)

print(issubclass(KeyError, LookupError), issubclass(ValueError, LookupError))
```

```text
Caught KeyError
Caught IndexError - list index out of range
True False
```

`except ValueError` would catch neither, because `KeyError` and `IndexError` are not built from `ValueError`.

### Custom exceptions

::: {.example title="A small exception family for the canteen wallet"}
1. **Make one parent** for all errors of the program: `WalletError`.
2. **Make a child for each problem.** Often `pass` is enough: the class name is the information.
3. **Add data if it helps.** `LowBalance` stores how much money is short.
4. **Raise** where the problem is found; **catch** where you know what to do.

```python
# wallet_errors.py - a custom exception hierarchy
class WalletError(Exception):
    """Parent of all wallet errors."""

class BadAmount(WalletError):
    pass

class LowBalance(WalletError):
    def __init__(self, need, have):
        super().__init__(f"need Rs {need}, have Rs {have}")
        self.short = need - have

def pay(balance, amount):
    if amount <= 0:
        raise BadAmount("amount must be above 0")
    if amount > balance:
        raise LowBalance(amount, balance)
    return balance - amount

for amount in [60, -5, 180]:
    try:
        print("Left:", pay(100, amount))
    except LowBalance as e:
        print("Please add Rs", e.short)
    except WalletError as e:
        print("Wallet problem:", e)
print(pay(100, 180))
```

```text
Left: 40
Wallet problem: amount must be above 0
Please add Rs 80
Traceback (most recent call last):
  File "wallet_errors.py", line 27, in <module>
    print(pay(100, 180))
          ^^^^^^^^^^^^^
  File "wallet_errors.py", line 17, in pay
    raise LowBalance(amount, balance)
LowBalance: need Rs 180, have Rs 100
```

- **`super().__init__(message)`** gives the message to `Exception`, which shows it in the traceback.
- Python tries the `except` lines **from top to bottom** and uses the first that fits. So write the child (`LowBalance`) before the parent (`WalletError`).
- The last line has no `try`, so the exception stops the program. Nobody can ignore it.
:::

::: try
Write a custom exception `InvalidMarks`, a child of `ValueError`. Write `check(marks)` that raises it with the message `marks must be 0 to 100` when needed, and otherwise returns `marks`. Test 75 and 120 in a loop. Step 1: `class InvalidMarks(ValueError): pass`. Step 2: in the loop use `try` and `except ValueError as e`. Why does this `except` catch your exception?
:::

::: misconception
"A custom exception should inherit from `BaseException`, because it is the top." Then `except Exception` would not catch it. Inherit from `Exception`, or from a fitting child such as `ValueError`.
:::

::: keyidea
Exceptions are objects of classes in an inheritance tree: `except Parent` also catches every child, and your own exception is a class that inherits from `Exception`.
:::

::: check
1. Does `except ArithmeticError` catch the error from `10 / 0`? Use Figure 2.9.
2. What goes wrong in `wallet_errors.py` if `except WalletError` is written before `except LowBalance`?
3. Give one advantage of raising `LowBalance` over returning False.
:::

## 2.8 Iterators
`for` works on a list, a string, a dictionary and a `range`, which are very different inside. How can one statement walk through them all?

::: definition
An **iterator** is an object that gives its items one at a time: each call to `next()` returns the next item, and it remembers its place.

An **iterable** (Unit 1) is an object from which `iter()` can get an iterator, such as a list, string or range.

**`StopIteration`** is the exception an iterator raises when it has no more items.
:::

You met an iterator in Python I, Unit 6: `zip()`. In plain words: a book is an iterable; your bookmark is the iterator. Several readers can each have a bookmark in one book.

```python
>>> orders = ["momo", "tea"]
>>> it = iter(orders)
>>> next(it)
'momo'
>>> next(it)
'tea'
>>> next(it)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
StopIteration
>>> next(orders)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'list' object is not an iterator
```

### What a for loop really does
`for item in orders:` calls `iter(orders)` once, then `next()` before every pass, and stops quietly at `StopIteration`.

```mermaid
%% caption: Figure 2.10 — A for loop is iter() plus repeated next()
flowchart TD
  A["it = iter(orders)"] --> B["next(it)"]
  B --> C{StopIteration?}
  C -->|no| D[item = the value]
  D --> E[Run the body]
  E --> B
  C -->|yes| F[Statement after the loop]
```

### Writing your own iterator
The **iterator protocol** (the agreed rules) is two special methods:

- **`__iter__`** returns the iterator. `iter(x)` calls it.
- **`__next__`** returns the next item, or raises `StopIteration`. `next(x)` calls it.

::: {.example title="A countdown iterator"}
```python
# countdown.py - a class that works in a for loop
class Countdown:
    def __init__(self, start):
        self.now = start

    def __iter__(self):
        return self                  # this object is its own iterator

    def __next__(self):
        if self.now <= 0:
            raise StopIteration
        value = self.now
        self.now -= 1                # remember the place for next time
        return value

c = Countdown(3)
for n in c:
    print(n)
print("Again:", list(c))
print("New object:", list(Countdown(3)))
```

```text
3
2
1
Again: []
New object: [3, 2, 1]
```

1. **`__init__`** stores the place: `self.now`.
2. **`__next__`** first checks for the end, then saves the value, moves on and returns it.
3. **`Again: []`**: an iterator goes forward only. After the loop, `c.now` is 0, so `c` is used up. Make a new object to start again.
:::

| Criterion | Iterable | Iterator |
|---|---|---|
| Examples | list, str, dict, range | `iter([1, 2])`, `zip()`, `Countdown` |
| Must have | `__iter__` | `__iter__` and `__next__` |
| `next(x)` | TypeError (if it is not also an iterator) | next item or StopIteration |
| Loop over it twice | yes (list, str, range) | second loop gets nothing |

::: try
Write an iterator class `Multiples(n, limit)` that gives n, 2n, 3n, … up to and including `limit`. Print `list(Multiples(7, 30))`. Step 1: in `__init__` store `n`, `limit` and `self.now = n`. Step 2: in `__next__` stop when `self.now > self.limit`.
:::

::: misconception
"A list is an iterator, because I can loop over it." A list is an *iterable*: it has no memory of a place. The loop asks it for a new iterator each time, so you can loop over a list again and again.
:::

::: keyidea
A `for` loop calls `iter()` once and `next()` repeatedly until `StopIteration`; any class with `__iter__` and `__next__` can be looped over.
:::

::: check
1. `it = iter("tea")`. What do three calls of `next(it)` give, and what does the fourth do?
2. What goes wrong if `__next__` in `Countdown` never raises `StopIteration`?
3. Explain why two nested `for` loops over the same list work correctly.
:::

## 2.9 Generators
The `Countdown` class needed three methods for a simple idea. Is there a shorter way to make an iterator?

::: definition
A **generator function** is a function that contains `yield`. Calling it does not run the body; it returns a **generator**, which is an iterator.

**`yield value`** gives one value to the caller and **pauses** the function. The next `next()` continues from that point, with all local variables kept.
:::

```python
>>> def countdown(start):
...     while start > 0:
...         yield start
...         start -= 1
...
>>> g = countdown(3)
>>> type(g)
<class 'generator'>
>>> next(g)
3
>>> list(g)
[2, 1]
>>> for n in countdown(2):
...     print(n)
...
2
1
```

Four lines do the work of the whole class. Python writes `__iter__` and `__next__` for you, and raises `StopIteration` when the function ends. `list(g)` gave only the remaining items, because 3 was already taken.

### Watching it pause

```python
# cook.py - when does each line run?
def cook():
    print("  cooking momo")
    yield "momo"
    print("  cooking thukpa")
    yield "thukpa"
    print("  kitchen closed")

kitchen = cook()
print("Nothing cooked yet")
for dish in kitchen:
    print("Serve", dish)
```

```text
Nothing cooked yet
  cooking momo
Serve momo
  cooking thukpa
Serve thukpa
  kitchen closed
```

```mermaid
%% caption: Figure 2.11 — The for loop and the generator take turns
sequenceDiagram
  participant L as for loop
  participant G as cook()
  L->>G: next
  G-->>L: yield "momo" (pause)
  L->>L: print "Serve momo"
  L->>G: next (continue)
  G-->>L: yield "thukpa" (pause)
  L->>L: print "Serve thukpa"
  L->>G: next (continue)
  G-->>L: function ends: StopIteration
```

Each dish is cooked only when it is asked for. This is **lazy evaluation**: a value is computed only when needed. It saves memory, because one item exists at a time, and it allows sequences with no end.

::: {.interactive file="generator-pause.html"}
In `cook.py`, replace the last two lines (the `for` loop) with one line: `print("Serve", next(kitchen))`. Predict the whole output. Is `kitchen closed` printed? Make the change on the page, step through it, and find the line where `cook()` is still waiting at the end.
:::

| Criterion | `return` | `yield` |
|---|---|---|
| Effect | ends the function | pauses the function |
| How many values | one, once | many, one per `next()` |
| Local variables | lost | kept until the next call |
| Calling the function gives | the value | a generator |

::: {.example title="Token numbers without an end"}
A bank gives token numbers all day; nobody knows the last one.

```python
# tokens.py - an endless generator, used safely
def tokens(prefix):
    number = 1
    while True:                      # endless, but it pauses at yield
        yield f"{prefix}-{number:03d}"
        number += 1

deposit = tokens("D")
loan = tokens("L")
print(next(deposit), next(deposit), next(loan), next(deposit))
for t in deposit:
    if t == "D-006":
        break
    print(t)
```

```text
D-001 D-002 L-001 D-003
D-004
D-005
```

1. **`while True`** is safe here: the function stops at each `yield` and waits.
2. **Two generators, two counters.** `deposit` and `loan` each keep their own `number`.
3. **The loop continues** from D-004. `break` is needed; `list(deposit)` would never finish.
:::

### Generator expressions
A **generator expression** looks like a list comprehension with round brackets. It makes a generator, not a list:

```python
>>> squares = [n * n for n in range(1, 5)]
>>> squares
[1, 4, 9, 16]
>>> sum(n * n for n in range(1, 5))
30
>>> import sys
>>> big_list = [n for n in range(100000)]
>>> big_gen = (n for n in range(100000))
>>> sys.getsizeof(big_gen) < 1000 < sys.getsizeof(big_list)
True
```

`sys.getsizeof()` gives the size of an object in bytes. The generator takes under 1,000 bytes; the list takes many thousands.

| Criterion | Iterator class | Generator function | List |
|---|---|---|---|
| Code needed | `__iter__`, `__next__`, stored state | a function with `yield` | `[...]` or `append()` |
| Memory | one item at a time | one item at a time | all items |
| Use again, index, `len()` | no | no | yes |
| Choose it when | the object needs other methods too | you need each item once, or there are very many | you need the items again |

::: try
Write a generator `evens(limit)` that yields 2, 4, 6, … up to and including `limit`. Print `list(evens(10))`, then use a generator expression with `sum()` to add the squares of these numbers. Step 1: start with `n = 2` and `while n <= limit:`.
:::

::: misconception
"Calling a generator function runs it." `cook()` alone prints nothing; it only builds the generator. The body starts at the first `next()`, which a `for` loop or `list()` calls for you.
:::

::: keyidea
A function with `yield` returns a generator: an iterator that computes one value at a time and pauses in between.
:::

::: check
1. After `g = countdown(3)`, `list(g)` is called twice. What does each call give?
2. A file has two million marks and you need only their sum. Would you build a list or use a generator? Why?
3. What is the type of `(x for x in [1, 2])`?
:::

## 2.10 Create your own functions
Every unit from here on is built from small functions. Python I, Unit 5 taught how to write them. What more can you do with a function once it exists?

::: definition
A **user-defined function** is a named block of code that you create with `def`. It runs when it is called and can send back a result with `return`.

A **first-class object** is a value that can be stored in a variable, put in a list or dictionary, and passed to a function. In Python, functions are first-class objects.
:::

A quick recall of the parts:

```python
>>> def bill(plates, price=180):
...     """Return the cost of some plates of momo."""
...     return plates * price
...
>>> bill(2)
360
>>> bill.__doc__
'Return the cost of some plates of momo.'
```

The header names the function and its parameters; the docstring explains it; `return` sends the result to the caller. A good function does **one** job, has a verb or clear noun as its name, and *returns* its result instead of printing it. A **method** is the same thing written inside a class, with `self` first.

### A function is a value too
Without brackets, a function name refers to the function itself. You used this with `sorted(..., key=...)` and `map()` in Python I.

::: {.example title="A menu of actions without an if chain"}
```python
# actions.py - functions stored in a dictionary
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def apply(action, a, b):
    return action(a, b)              # call whatever function came in

actions = {"+": add, "-": subtract}  # no brackets: do not call yet
for symbol in ["+", "-"]:
    print(500, symbol, 180, "=", apply(actions[symbol], 500, 180))
```

```text
500 + 180 = 680
500 - 180 = 320
```

1. **`{"+": add}`** stores the function itself. Writing `add()` here would call it, with no arguments, and fail.
2. **`action(a, b)`** calls the function that was passed in.
3. A new action needs one function and one dictionary entry. The buttons of Unit 5 use the same idea: you give a button the *name* of a function to call.
:::

```mermaid
%% caption: Figure 2.12 — The function object and the call are different things
flowchart LR
  A["add"] --> B["the function itself<br/>(can be stored, passed)"]
  C["add(500, 180)"] --> D["runs the body"] --> E["680"]
```

::: try
Add multiplication to `actions.py` under the symbol `"x"` and print `500 x 3`. Step 1: write `multiply(a, b)`. Step 2: add it to the dictionary.
:::

::: misconception
"`f` and `f()` mean the same." `f` is the function; `f()` runs it and stands for its result. Passing `f()` where a function is expected passes the result instead, often `None`.
:::

::: keyidea
A function is an object: its name without brackets is a value you can store and pass; brackets call it.
:::

::: check
1. What does `x = bill` do, and what does `x(3)` then give?
2. State one difference between a function and an instance method.
:::

## 2.11 Function Parameters
Someone calls `bill(1000, 100, 13)`. Is 100 a discount or a delivery charge? How can a function *force* its callers to be clear?

::: definition
A **parameter** is a name in the function definition; an **argument** is the value given in the call (Python I, Unit 5).

A **keyword-only parameter** comes after a `*` in the parameter list and can be given only as `name=value`.

A **positional-only parameter** comes before a `/` and can be given only by position.
:::

You know positional, keyword and default parameters. The two new marks, `*` and `/`, are separators, not parameters:

```python
>>> def bill(amount, *, discount=0, delivery=0):
...     return amount - discount + delivery
...
>>> bill(1000, discount=100)
900
>>> bill(1000, 100)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: bill() takes 1 positional argument but 2 were given
```

Now a careless call fails at once instead of giving a wrong bill. You saw `/` in `help(len)` (Python I, Unit 1): `len(obj, /)` means that you cannot write `len(obj="momo")`.

| In the definition | Kind | Allowed calls |
|---|---|---|
| `def f(a, /)` | positional-only | `f(1)` |
| `def f(a)` | ordinary | `f(1)`, `f(a=1)` |
| `def f(a=5)` | ordinary with a default | `f()`, `f(1)`, `f(a=1)` |
| `def f(*, a)` | keyword-only, required | `f(a=1)` |

Default values have one famous trap, a list as a default (Python I, Unit 5, "the mutable default trap"); Unit 4 returns to it.

### What does the function receive?
A parameter becomes another name for the **same object** the caller gave (aliasing, Python I, Unit 5). So two actions behave differently:

::: {.example title="Changing an object or giving the name a new one"}
```python
# passing.py - mutate or reassign?
def add_item(order):
    order.append("tea")              # changes the caller's list

def replace(order):
    order = ["pizza"]                # only the local name moves
    return order

mine = ["momo"]
add_item(mine)
print(mine)
new = replace(mine)
print(mine, new)
```

```text
['momo', 'tea']
['momo', 'tea'] ['pizza']
```

1. **`add_item`**: `order` and `mine` are two names for one list, so `append()` is seen by the caller.
2. **`replace`**: `=` makes the local name `order` refer to a new list. `mine` still refers to the old one.
3. Numbers and strings are immutable, so a function can never change the caller's value; it must return a new one. A tuple is immutable too, but a list inside it can still be changed (Python I, Unit 6).
:::

```mermaid
%% caption: Figure 2.13 — append() changes the shared list; = moves only the local name
flowchart LR
  subgraph add_item
    M1[mine] --> L1["['momo', 'tea']"]
    O1[order] --> L1
  end
  subgraph replace
    M2[mine] --> L2["['momo', 'tea']"]
    O2["order (after =)"] --> L3["['pizza']"]
  end
```

::: try
Write `ticket(route, *, seats=1, student=False)`: Rs 50 per seat, half price for students. Return the cost. Call it for 2 student seats to Patan. Step 1: `cost = 50 * seats`. Then predict what `ticket("Patan", 2)` does.
:::

::: misconception
"The `*` in `def bill(amount, *, discount=0)` is an argument I must pass." It takes no value. It only says: everything after me must be given by name.
:::

::: keyidea
`*` forces later parameters to be given by name, `/` forces earlier ones to be given by position, and a parameter is a new name for the caller's own object.
:::

::: check
1. For `def f(a, /, b, *, c)`, which of these work: `f(1, 2, c=3)`, `f(1, b=2, c=3)`, `f(a=1, b=2, c=3)`?
2. `def double(n): n = n * 2`. After `x = 5` and `double(x)`, what is `x`? How would you fix the function?
:::

## 2.12 Variable Arguments
`print()` accepts one value or twenty. `max(3, 9)` and `max(3, 9, 4)` both work. How do you write such a function, and how do you pass a whole list to it?

::: definition
**Variable arguments** are arguments whose number is not fixed in the definition.

**`*args`** in a definition collects all extra positional arguments into a **tuple**. **`**kwargs`** collects all extra keyword arguments into a **dictionary**.

**Argument unpacking** is the opposite, in a call: `f(*items)` spreads a sequence into separate positional arguments, and `f(**d)` spreads a dictionary into keyword arguments.
:::

Only the stars matter; `args` and `kwargs` are customary names. Python I, Unit 5 introduced collecting. Here you combine both directions.

```mermaid
%% caption: Figure 2.14 — A star collects in a definition and spreads in a call
flowchart LR
  A["call: total(180, 35, 60)"] -->|"def total(*prices): collect"| B["prices = (180, 35, 60)"]
  C["prices = [180, 35, 60]"] -->|"total(*prices): spread"| D["total(180, 35, 60)"]
```

::: {.example title="A mark sheet for any number of subjects"}
```python
# mark_sheet.py - collect in the definition, spread in the call
def mark_sheet(name, *marks, full=100, **details):
    percent = sum(marks) / (full * len(marks)) * 100
    print(f"{name}: {marks} = {percent:.1f}%")
    for key, value in details.items():
        print(f"  {key}: {value}")

mark_sheet("Sita", 78, 64, 85)
mark_sheet("Ram", 35, 41, full=50, year=1, section="B")

scores = [70, 90]
info = {"year": 2, "section": "A"}
mark_sheet("Gita", *scores, **info)
```

```text
Sita: (78, 64, 85) = 75.7%
Ram: (35, 41) = 76.0%
  year: 1
  section: B
Gita: (70, 90) = 80.0%
  year: 2
  section: A
```

1. **`"Ram"`** fills `name`; the other positional values, 35 and 41, go into the tuple `marks`.
2. **`full=50`** matches a named parameter. A parameter after `*marks` is keyword-only (topic 2.11).
3. **`year` and `section`** match no parameter, so they go into the dictionary `details`.
4. **The last call** spreads both collections. It means `mark_sheet("Gita", 70, 90, year=2, section="A")`.
5. **Check:** (78 + 64 + 85) / 300 = 75.7%; (35 + 41) / 100 = 76%; 160 / 200 = 80%.
:::

The order in a definition is: ordinary parameters, `*args`, keyword-only parameters, `**kwargs`. These stars are also useful in a child class that only passes arguments on to its parent:

```python
>>> class Person:
...     def __init__(self, name, phone):
...         self.name, self.phone = name, phone
...
>>> class Student(Person):
...     def __init__(self, roll, *args, **kwargs):
...         super().__init__(*args, **kwargs)
...         self.roll = roll
...
>>> s = Student(12, "Sita", phone="9841000001")
>>> s.roll, s.name, s.phone
(12, 'Sita', '9841000001')
```

`Student` does not need to know the parent's parameters.

::: try
Write `order(customer, *items, **prices)` that prints the customer and the total price of the items, looking each item up in `prices`. Call it with `menu = {"momo": 180, "tea": 35}` so that Hari orders one momo and two teas. Step 1: the call is `order("Hari", "momo", "tea", "tea", **menu)`. Unit 4 uses variable arguments again.
:::

::: misconception
"If I have a list, I can pass it straight to `*args`." `total([180, 35])` gives one argument, so `args` is `([180, 35],)`: a tuple holding one list. Spread it with `total(*[180, 35])`.
:::

::: keyidea
In a definition, `*` and `**` collect extra arguments into a tuple and a dictionary; in a call, they spread a sequence or dictionary into separate arguments.
:::

::: check
1. For `def f(a, *args, **kwargs)`, what are `a`, `args` and `kwargs` in `f(1, 2, 3, x=4)`?
2. `nums = [4, 9, 2]`. Why does `print(*nums)` show `4 9 2` but `print(nums)` show `[4, 9, 2]`?
3. What happens in `mark_sheet("Anil")`? Explain, and suggest a fix.
:::

## 2.13 Scope of a Function
Ten functions in one program all use the name `total`. Why do they not disturb each other, and what if one of them *wants* to change an outer `total`?

::: definition
The **scope** of a name is the part of the program where the name can be used.

**LEGB** is the order in which Python searches for a name: **L**ocal, **E**nclosing, **G**lobal, **B**uilt-in.

**`global x`** makes assignments to `x` in a function change the global variable. **`nonlocal x`** makes them change the variable `x` of the enclosing (outer) function.
:::

Python I, Unit 5 introduced LEGB and `global`. A **nested function** is a function defined inside another one; for it, the outer function is the *enclosing* scope.

```mermaid
%% caption: Figure 2.15 — Scopes are nested; Python searches from the inside outwards
flowchart TD
  subgraph B["Built-in: print, len, sum"]
    subgraph G["Global: names at the top level of the file"]
      subgraph E["Enclosing: names of the outer function"]
        L["Local: names of the running function"]
      end
    end
  end
```

::: {.example title="Four assignments to x, and who changes what"}
```python
# scope_demo.py - local, nonlocal and global assignment
x = "global"

def outer():
    x = "enclosing"

    def use_local():
        x = "local"                  # a new local variable

    def use_nonlocal():
        nonlocal x
        x = "changed by nonlocal"    # changes outer's x

    def use_global():
        global x
        x = "changed by global"      # changes the file's x

    use_local()
    print("1:", x)
    use_nonlocal()
    print("2:", x)
    use_global()
    print("3:", x)

outer()
print("4:", x)
```

```text
1: enclosing
2: changed by nonlocal
3: changed by nonlocal
4: changed by global
```

1. **Line 1:** `use_local()` made its own `x`, so `outer`'s `x` is unchanged.
2. **Line 2:** `nonlocal` changed the `x` of `outer`.
3. **Line 3:** `use_global()` changed the *global* `x`. But `print` inside `outer` finds the enclosing function's own `x` first.
4. **Line 4:** at the top level, the global `x` is the changed one.
:::

| Criterion | (no keyword) | `nonlocal x` | `global x` |
|---|---|---|---|
| `x = 5` in the function changes | a local `x` | the enclosing function's `x` | the global `x` |
| `x` must exist already? | no | yes, or SyntaxError | no |
| Needed only to read `x`? | no | no | no |

Python decides what is local **before the function runs**: a name assigned anywhere in a function is local in the whole function. That is why `count += 1` without `global` gives an **UnboundLocalError**, which you saw in Python I.

### A function that remembers
A **closure** is a nested function that keeps using the variables of its outer function after the outer function has ended.

```python
>>> def make_counter():
...     count = 0
...     def step():
...         nonlocal count
...         count += 1
...         return count
...     return step
...
>>> gate_a = make_counter()
>>> gate_b = make_counter()
>>> gate_a(), gate_a(), gate_b()
(1, 2, 1)
```

Each call of `make_counter()` creates a new `count`, and the returned `step` keeps it. It behaves like a small object with one attribute and one method.

### A class body is not in LEGB
Methods do **not** see the names of their class directly. That is why you write `self.balance` or `Member.total`, never just `total`.

::: try
Predict the output. Step 1: list which `n` is local, enclosing and global. Step 2: follow the calls.

```python
# puzzle.py
n = 1
def f():
    n = 10
    def g():
        nonlocal n
        n += 5
        return n
    return g() + n
print(f(), n)
```
:::

::: misconception
"`if` and `for` blocks have their own scope, as in C." In Python these blocks share the scope they are in; functions make a new one. After `for i in range(3): pass`, the name `i` still exists and is 2.
:::

::: keyidea
Python searches Local, Enclosing, Global, Built-in; assignment creates a local name unless `nonlocal` or `global` says otherwise.
:::

::: check
1. A program has `sum = 0` at the top and later calls `sum([1, 2])`. Explain the error with LEGB.
2. In `make_counter()`, what goes wrong if you remove `nonlocal count`?
3. Why is passing a value in and returning a result usually better than `global`?
:::

## 2.14 Create a Module
Your billing functions are useful in three programs. Copying them means three places to correct when VAT changes. How can three programs share one file?

::: definition
A **module** is a Python file whose names (functions, classes, variables) other programs can use. Its name is the file name without `.py`.

To **import** a module is to load it so your program can use its names.

A **package** is a folder of modules; people also use the word for a library you install with `pip`.
:::

There are three sources of modules: the standard library (`math`, `os`, `sys`), your own files, and packages from the internet, installed with `pip` (Unit 8 installs Django this way).

::: {.example title="A canteen module and a program that uses it"}
Save both files in the **same folder**.

```python
# canteen.py - prices and billing, shared by many programs
"""Billing functions for the college canteen."""
VAT = 0.13
menu = {"momo": 180, "tea": 35, "thukpa": 200}

def subtotal(*items):
    """Return the price of the items without VAT."""
    return sum(menu[item] for item in items)

def with_vat(amount):
    """Return the amount including VAT."""
    return round(amount * (1 + VAT), 2)

if __name__ == "__main__":
    print("Testing canteen.py")
    print(subtotal("momo", "tea") == 215)
```

```text
Testing canteen.py
True
```

```python
# sale.py - uses the canteen module
import canteen

amount = canteen.subtotal("momo", "tea", "tea")
print("Subtotal:", amount)
print("With VAT:", canteen.with_vat(amount))
```

```text
Subtotal: 250
With VAT: 282.5
```

1. **Run `canteen.py` directly** (`python canteen.py` in the Windows Command Prompt, or F5 in IDLE): the test at the bottom runs.
2. **Run `sale.py`:** `import canteen` runs the module's code once, which creates its functions and variables. The test does *not* run.
3. **`canteen.subtotal`**: the dot says which module the name comes from, just as it does for objects.
4. **Check:** 180 + 35 + 35 = 250, and 250 × 1.13 = 282.5.
:::

### The line if __name__ == "__main__"
Python gives every module a variable **`__name__`**. In the file you run, it is `"__main__"`. In an imported file, it is the module's name, such as `"canteen"`. So the block under this `if` runs only when the file itself is run.

```mermaid
%% caption: Figure 2.16 — The same file, run or imported
flowchart TD
  A[canteen.py] --> B{How is it used?}
  B -->|"python canteen.py"| C["__name__ is '__main__'"]
  B -->|"import canteen"| D["__name__ is 'canteen'"]
  C --> E[Definitions and test block run]
  D --> F[Only the definitions run]
```

### Forms of import

| Form | Use the name as | Remarks |
|---|---|---|
| `import canteen` | `canteen.with_vat(100)` | clearest; no name clashes |
| `import canteen as c` | `c.with_vat(100)` | short name for a long module |
| `from canteen import with_vat, menu` | `with_vat(100)` | only the names you need |
| `from canteen import *` | `with_vat(100)` | avoid: it hides where names come from and may replace your own |

To try these in a shell, the shell must look in the folder of your files:

- **IDLE:** open `sale.py` and press F5. The shell then looks in that folder.
- **Windows Command Prompt:** go to the folder with `cd`, then type `python`.

```python
>>> import canteen as c
>>> c.with_vat(100)
113.0
>>> from canteen import menu
>>> menu["tea"]
35
>>> c.__name__
'canteen'
>>> import cantin
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'cantin'
```

(Python 3.15 adds a hint to the last line: `Did you mean: 'canteen'?`)

### How Python finds a module
After the few modules built into Python itself, such as `sys`, Python searches the folders in the list `sys.path`, in order. The folder of the program you run comes first, then the standard library, then installed packages. If the module is in none of them, you get **ModuleNotFoundError**. Three practical points:

- Write `import canteen`, not `import canteen.py`.
- A module is loaded **once** per run. If you edit `canteen.py`, save it and press F5 on `sale.py` again: F5 restarts the shell and loads the new version.
- Python saves the module's bytecode in a folder `__pycache__`. You may ignore or delete it.

::: try
Create `shapes.py` with functions `square(side)` and `circle(r)` that return areas (use `math.pi`), and a test under `if __name__ == "__main__":`. Then write `paint.py`, which imports only `circle` and prints the area for r = 7 with 2 decimals. Step 1: `shapes.py` begins with `import math`.
:::

::: misconception
"I can name my file anything." If you save your file as `random.py`, then `import random` in that folder loads **your** file, not the standard library's, because your folder is searched first. Never give a file the name of a module you need.
:::

::: keyidea
A module is a `.py` file you can import; code under `if __name__ == "__main__":` runs only when the file is run directly.
:::

::: check
1. What would `sale.py` print in addition if `canteen.py` had its two `print` lines without the `if`? Explain.
2. After `from canteen import menu`, does `canteen.VAT` work? Why?
3. Your program says `ModuleNotFoundError: No module named 'canteen'`, but the file exists. What is the likely cause?
:::

## Connections
This unit continues Unit 1: strings, lists and dictionaries are classes, and the `for` loop runs on iterators. Unit 3 uses the exception tree to handle errors fully, including several exceptions at once. Unit 4 returns to default and variable arguments and shows ready-made collection classes.

In Unit 5, each window and button is an object, and you give a button a function to call. In Unit 8, you make a thread by inheriting from a class, and Django builds web pages and database tables from classes you write. Programmers everywhere divide work the same way: one class for one kind of thing, one module for one subject.

## Summary
- A class is a blueprint; an object is one instance of it. In Python 3 every class is new-style, because it has `object` as its root.
- `__init__` sets up each new object; `self` is the object itself. `obj.method(x)` means `Class.method(obj, x)`.
- Instance attributes belong to one object; class attributes are shared. Never keep per-object lists in the class body.
- A child class inherits from its parent, may override methods, and reaches the parent's version with `super()`.
- Polymorphism: one call, many behaviours. Duck typing: Python asks whether the method exists, not what the class is.
- Exceptions are classes; `except Parent` catches every child. Custom exceptions inherit from `Exception`.
- An iterator has `__iter__` and `__next__` and raises `StopIteration` at the end; a generator function makes one with `yield`.
- `*args` collects into a tuple and `**kwargs` into a dictionary; in a call, the stars spread. Parameters after `*` must be given by name.
- Names are searched in the order Local, Enclosing, Global, Built-in; `nonlocal` and `global` change where assignment goes.
- A module is an importable `.py` file; `if __name__ == "__main__":` protects its test code.

## Key terms
| Term | Meaning |
|---|---|
| Class | a blueprint that describes the data and methods of a kind of object |
| Object (instance) | one actual thing made from a class |
| Attribute | a piece of data that belongs to an object or class |
| Instance method | a function in a class that works on one object through `self` |
| OOP | writing programs as objects that hold data and methods together |
| Encapsulation | keeping data and its methods together, and changing the data only through the methods |
| Abstraction | using an object by what it does, without knowing how it works inside |
| New-style class | a class with `object` as its base; every class in Python 3 |
| `__init__` | the special method that sets up a new object |
| `self` | the first parameter of a method: the object it works on |
| Instance attribute / class attribute | data of one object / data shared by all objects of the class |
| Special method | a method such as `__str__` that Python calls for you |
| Inheritance | building a new class from an existing one |
| Base class / derived class | the parent / the child in inheritance |
| Method overriding | a child defines a method again that its parent already has |
| `super()` | gives access to the parent's version of a method |
| Method resolution order (MRO) | the fixed order in which classes are searched for a method |
| Polymorphism | the same call works on objects of different classes |
| Duck typing | using an object by the methods it has, not by its class |
| Operator overloading | giving an operator a meaning for your own class |
| Exception / custom exception | an object that signals an error / an exception class you write |
| Raise | to signal an error, so that normal flow stops |
| Iterable | an object from which `iter()` can get an iterator |
| Iterator | an object that gives items one at a time through `next()` |
| `StopIteration` | the exception that means "no more items" |
| Generator | an iterator made by a function with `yield` |
| `yield` | gives one value to the caller and pauses the function |
| Lazy evaluation | computing a value only when it is needed |
| First-class object | a value that can be stored and passed, as functions can |
| Keyword-only parameter | a parameter after `*`, given only as `name=value` |
| Positional-only parameter | a parameter before `/`, given only by position |
| Variable arguments | `*args` collects extra positional arguments in a tuple, `**kwargs` extra keyword arguments in a dictionary |
| Argument unpacking | spreading a sequence or dictionary into arguments in a call |
| Scope | the part of a program where a name can be used |
| LEGB | the search order Local, Enclosing, Global, Built-in |
| `global` / `nonlocal` | make assignment change the global variable / the enclosing function's variable |
| Closure | a nested function that keeps its outer function's variables |
| Module | a `.py` file whose names other programs can import |
| Package | a folder of modules; also a library installed with `pip` |

## Practice questions

### Short answer
**Q1.** Define class and object with one example. *[2 marks · Remember]*

**Q2.** What is the purpose of `self` and `__init__`? *[2 marks · Understand]*

**Q3.** What is a new-style class? Why is the term no longer needed in Python 3? *[2 marks · Understand]*

**Q4.** Differentiate between method overriding and method overloading. Which one does Python support directly? *[2 marks · Understand]*

**Q5.** Write a generator function `odds(n)` that yields the first `n` odd numbers. *[2 marks · Apply]*

**Q6.** Given `def f(a, *b, c=0, **d)`, write the values of `a`, `b`, `c` and `d` in `f(5, 6, 7, c=1, e=2)`. *[2 marks · Apply]*

**Q7.** What is the use of `if __name__ == "__main__":`? *[2 marks · Understand]*

**Q8.** `class Team: players = []`. Two teams are created, and adding a player to one adds it to both. Find the cause and correct the class. *[2 marks · Analyse]*

### Medium answer
**Q9.** Differentiate between instance attributes and class attributes. Write a class that uses both and show its output. *[5 marks · Apply]*

**Q10.** What is a custom exception? Explain the exception class hierarchy. Write a program that raises and catches an `AgeError` when an age typed as a string such as `" 15 "` is below 18. *[5 marks · Apply]* *(links Unit 1)*

**Q11.** Explain the LEGB rule, `global` and `nonlocal` with a suitable example. *[5 marks · Understand]*

**Q12.** What is a module? Create a module for temperature conversion and show three ways to import it. *[5 marks · Create]*

### Long answer
**Q13.** What is inheritance? Explain its types, method overriding and `super()`. Write a program with a base class `Employee` and derived classes for a teacher and a part-time teacher, and use it to show polymorphism. *[10 marks · Apply]*

**Q14.** What are iterators and generators? Explain how a `for` loop uses the iterator protocol. Write an iterator class and a generator function that both give the squares of 1 to n, and compare them. Print the squares in aligned columns. *[10 marks · Apply]* *(links Unit 1)*

### Application
**Q15.** A junior wrote this class for a college hostel. Each room has a number, a number of beds and a list of guests. *[10 marks · Evaluate]*

```python
# hostel.py - buggy version
class Room:
    guests = []

    def __init__(self, number, beds):
        self.number = number
        beds = beds

    def add(name):
        if len(self.guests) < self.beds:
            self.guests.append(name)

r1 = Room(101, 2)
r2 = Room(102, 3)
r1.add("Ram")
print(r2.guests)
```

(a) Find every error and explain its effect. (b) The method says nothing when a room is full. Judge whether this is a good design, and suggest a better one. (c) Write the corrected program with a custom exception `RoomFull`, and a child class `ACRoom` whose rent is Rs 2,000 more than the normal Rs 6,000. Show the output.

## Answers

### Before you start
1. `"momo"` is a string, an object of the class `str`. `upper` is one of its methods: a function that belongs to the value and is called with a dot.
2. `None`.
3. `[1, 2, 3]`. `b = a` does not copy the list; `a` and `b` are two names for one list (aliasing).

### 2.1 Classes in Python
1. The class is `list`; the object is the list `[70, 80]`, which `marks` refers to; a method is `append()` (or `sort()`, `pop()`).
2. One `Student` class and 500 `Student` objects. All students have the same kinds of data, so one plan is enough, but each has different values.

**Your turn:** class `Bus`. Attributes: route, number of seats, number of booked seats. Methods: book seats, give the number of free seats. Free seats need not be stored, because they are seats minus booked.

### 2.2 New Style Classes
1. `True`. Every Python 3 class has `object` as its root, and `5` is an object of the class `int`.
2. No. In Python 3, `class Bill(object):` and `class Bill:` mean the same. You may shorten it, but nothing changes.

### 2.3 Creating Classes
1. `title = title` only gives the local variable `title` its own value again. Nothing is stored in the object, so `b.title` later raises an AttributeError.
2. `self` is the new object, which Python passes. `copies` takes its default value, 1.
3. Opening hours: a class attribute, because all customers share one value and you change it in one place. Balance: an instance attribute, because it differs for each customer.

**Your turn:**

```python
# menu_item.py - instance attributes and a shared VAT rate
class MenuItem:
    vat = 0.13

    def __init__(self, name, price):
        self.name = name
        self.price = price

for item in [MenuItem("Momo", 180), MenuItem("Tea", 35)]:
    print(f"{item.name}: Rs {item.price * (1 + item.vat):.2f}")
```

```text
Momo: Rs 203.40
Tea: Rs 39.55
```

`item.vat` is not found in the object, so Python uses the class attribute.

### 2.4 Instance Methods
1. `Wallet.deposit(ram, 500)`.
2. Without `self.`, `balance` is a local variable of the method. `balance -= amount` tries to read it before it has a value, so Python raises an UnboundLocalError. Write `self.balance -= amount`.
3. `pay()` checks the balance first, so a payment can never make it negative. `sita.balance -= 50` skips the check, and if the rule changes later, such lines would all have to be found and corrected.

**Your turn:**

```python
# bus.py - a method that protects the seat count
class Bus:
    def __init__(self, seats):
        self.seats = seats
        self.booked = 0

    def free(self):
        return self.seats - self.booked

    def book(self, n):
        if n > self.free():
            return False
        self.booked += n
        return True

bus = Bus(30)
print(bus.book(28), bus.free())
print(bus.book(5), bus.free())
```

```text
True 2
False 2
```

The second booking fails, and the number of free seats stays 2.

### 2.5 Inheritance
1. `Person`'s. Python looks in `Teacher` first, does not find `contact`, and goes up to the parent `Person`.
2. A car *has an* engine: store an `Engine` object inside the `Car` object. A savings account *is an* account: use inheritance, `class SavingsAccount(Account)`.
3. `I am Sita`. Python would go up to `Person` and use its `introduce()`.

**Your turn:**

```python
# savings.py - a child of Wallet (a short copy of the parent is included)
class Wallet:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def __str__(self):
        return f"{self.owner}: Rs {self.balance:,.2f}"

class SavingsWallet(Wallet):
    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)
        self.rate = rate

    def add_interest(self):
        self.deposit(self.balance * self.rate / 100)

w = SavingsWallet("Sita", 1000, 5)
w.add_interest()
print(w)
```

```text
Sita: Rs 1,050.00
```

Interest is 1,000 × 5 / 100 = 50. `deposit()` and `__str__()` are inherited.

### 2.6 Polymorphism
1. `AttributeError: 'str' object has no attribute 'name'`. Python does not check the class when the function is called. The error comes when `checkout()` uses `method.name`, because a string has no such attribute: it does not "quack" like a payment.
2. Write one class with `name = "Bank transfer"` and a `fee()` method that returns 10. Change nothing in `checkout()`.
3. `__len__`, which returns the number of songs.

**Your turn:**

```python
# areas.py - duck typing: both classes have area()
class Circle:
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r * self.r

class Rectangle:
    def __init__(self, l, b):
        self.l = l
        self.b = b

    def area(self):
        return self.l * self.b

total = 0
for shape in [Circle(10), Rectangle(4, 5)]:
    total += shape.area()
print("Total area:", total)
```

```text
Total area: 334.0
```

3.14 × 100 = 314, plus 4 × 5 = 20.

### 2.7 Exception Classes & Custom Exceptions
1. Yes. `10 / 0` raises ZeroDivisionError, which is a child of ArithmeticError, and `except` also catches children.
2. `LowBalance` is a child of `WalletError`, and Python uses the first `except` that fits. So the parent's line would catch it, and "Please add Rs 80" would never be printed.
3. Any one: the caller cannot ignore it by accident, because an uncaught exception stops the program; or the exception carries information, such as how much is short.

**Your turn:**

```python
# check_marks.py - a custom child of ValueError
class InvalidMarks(ValueError):
    pass

def check(marks):
    if marks < 0 or marks > 100:
        raise InvalidMarks("marks must be 0 to 100")
    return marks

for m in [75, 120]:
    try:
        print("OK:", check(m))
    except ValueError as e:
        print("Error:", e)
```

```text
OK: 75
Error: marks must be 0 to 100
```

`InvalidMarks` is a child of `ValueError`, so `except ValueError` catches it.

### 2.8 Iterators
1. `'t'`, `'e'`, `'a'`. The fourth call raises StopIteration.
2. The loop never ends: it goes on with 0, -1, -2, … It is an infinite loop.
3. Each `for` calls `iter()` on the list and gets its own new iterator with its own place. So the inner loop does not disturb the outer one.

**Your turn:**

```python
# multiples_iter.py - an iterator of multiples
class Multiples:
    def __init__(self, n, limit):
        self.n = n
        self.limit = limit
        self.now = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.now > self.limit:
            raise StopIteration
        value = self.now
        self.now += self.n
        return value

print(list(Multiples(7, 30)))
```

```text
[7, 14, 21, 28]
```

### 2.9 Generators
1. First `[3, 2, 1]`, then `[]`. A generator is an iterator, so it is used up after one pass.
2. A generator. You need each mark only once, so there is no reason to keep two million in memory; `sum()` takes them one at a time.
3. `generator`. Round brackets make a generator expression, not a tuple.

**Your turn:**

```python
# evens.py - a generator and a generator expression
def evens(limit):
    n = 2
    while n <= limit:
        yield n
        n += 2

print(list(evens(10)))
print(sum(n * n for n in evens(10)))
```

```text
[2, 4, 6, 8, 10]
220
```

4 + 16 + 36 + 64 + 100 = 220.

### 2.10 Create your own functions
1. `x = bill` gives the function a second name; it does not call it. `x(3)` calls the same function and gives 3 × 180 = 540.
2. A function is called by its name, `bill(2)`. An instance method is written inside a class, is called on an object, `w.pay(2)`, and receives that object as `self`.

**Your turn:**

```python
# actions2.py - one more action
def multiply(a, b):
    return a * b

actions = {"x": multiply}
print(500, "x", 3, "=", actions["x"](500, 3))
```

```text
500 x 3 = 1500
```

In the full program, write `actions = {"+": add, "-": subtract, "x": multiply}`.

### 2.11 Function Parameters
1. `f(1, 2, c=3)` and `f(1, b=2, c=3)` work. `f(a=1, b=2, c=3)` fails with a TypeError, because `a` is before `/` and is positional-only.
2. `x` is still 5. `n = n * 2` only makes the local name `n` refer to a new number. Return the result and store it: `return n * 2`, then `x = double(x)`.

**Your turn:**

```python
# ticket.py - keyword-only parameters make the call clear
def ticket(route, *, seats=1, student=False):
    cost = 50 * seats
    if student:
        cost = cost / 2
    return cost

print(ticket("Patan", seats=2, student=True))
```

```text
50.0
```

`ticket("Patan", 2)` raises `TypeError: ticket() takes 1 positional argument but 2 were given`, because `seats` is keyword-only.

### 2.12 Variable Arguments
1. `a` is 1, `args` is the tuple `(2, 3)`, and `kwargs` is the dictionary `{'x': 4}`.
2. `print(*nums)` spreads the list, so `print` receives three arguments and puts a space between them. `print(nums)` receives one argument, the list, and shows it with brackets.
3. `marks` is an empty tuple, so `full * len(marks)` is 0 and Python raises ZeroDivisionError. Check first: `if not marks:` print "no marks" and `return`.

**Your turn:**

```python
# order_total.py - *items collects, **menu spreads
def order(customer, *items, **prices):
    total = 0
    for item in items:
        total += prices[item]
    print(f"{customer}: Rs {total}")

menu = {"momo": 180, "tea": 35}
order("Hari", "momo", "tea", "tea", **menu)
```

```text
Hari: Rs 250
```

### 2.13 Scope of a Function
1. `TypeError: 'int' object is not callable`. Python finds the global name `sum`, which is the number 0, before it reaches the built-in function `sum`. Use another name, such as `total`.
2. `count += 1` then makes `count` local to `step()`. It is read before it has a value, so Python raises an UnboundLocalError.
3. The function then depends only on its arguments, so it is easy to test and reuse, and no other function can change its data by surprise.

**Your turn:**

```text
30 1
```

The global `n` is 1, `f` has its own `n` = 10 (the enclosing one for `g`). `g()` changes `f`'s `n` to 15 and returns 15. Then `+ n` reads `f`'s `n`, now 15, so the result is 15 + 15 = 30. The global `n` is still 1.

### 2.14 Create a Module
1. It would first print `Testing canteen.py` and `True`. An import runs the whole module, and nothing would protect the test lines.
2. No; it raises a NameError. This form creates only the name `menu`. The name `canteen` does not exist in your program. Add `import canteen`.
3. The file is in a different folder from the program you run, so it is not in any folder of `sys.path`. Put both files in one folder. If you typed the import in IDLE's shell, the shell may not be looking in your folder: open `sale.py` and press F5 first. (Also check the spelling.)

**Your turn:**

```python
# shapes.py - a small module
import math

def square(side):
    return side * side

def circle(r):
    return math.pi * r * r

if __name__ == "__main__":
    print(square(4) == 16)
```

```text
True
```

```python
# paint.py - imports one function
from shapes import circle

print(f"Area: {circle(7):.2f}")
```

```text
Area: 153.94
```

### Practice questions
**Q1.** A class is a blueprint that describes the data and methods of a kind of thing. An object is one actual thing made from it. Example: `Book` is a class; `Book("Muna Madan")` is an object with its own title.

**Q2.** `__init__` is a special method that runs automatically when an object is created and stores its first attributes. `self` is the first parameter of every instance method; it refers to the object being worked on, so `self.name = name` stores data in that object.

**Q3.** A new-style class has the built-in class `object` as its base, directly or through other classes. In Python 2 you had to write `class A(object):` to get one. In Python 3 every class has `object` as its root, so there is no other kind.

**Q4.** Overriding: a child class defines a method with the same name as its parent's, and the child's version is used. Overloading: several methods with the same name but different parameters in one class. Python supports overriding. In one class, a second definition replaces the first, so default values or `*args` are used instead of overloading.

**Q5.**

```python
# odds.py
def odds(n):
    for i in range(n):
        yield 2 * i + 1

print(list(odds(5)))
```

```text
[1, 3, 5, 7, 9]
```

**Q6.** `a` is 5, `b` is `(6, 7)`, `c` is 1 and `d` is `{'e': 2}`.

**Q7.** `__name__` is `"__main__"` only in the file that is run directly. Code under this `if`, such as tests, runs when the file is run but not when the file is imported as a module.

**Q8.** `players` is a class attribute, so there is one list shared by all teams, and `append()` changes that list. Create it for each object:

```python
# team.py
class Team:
    def __init__(self):
        self.players = []

a, b = Team(), Team()
a.players.append("Sandeep")
print(a.players, b.players)
```

```text
['Sandeep'] []
```

**Q9.** Marking points: instance attribute defined, created with `self` (1 mark); class attribute defined, created in the class body and shared (1 mark); how Python looks one up, or what assignment does (1 mark); correct class with output (2 marks).

Model answer: An **instance attribute** belongs to one object. It is usually created in `__init__` with `self.name = value`, and each object has its own value. A **class attribute** is written directly in the class body. It belongs to the class and is shared by all objects.

When we read `obj.x`, Python looks in the object first and then in the class. When we assign `obj.x = value`, Python always writes into the object. So a class attribute must be changed through the class, as in `Student.college = "..."`; assigning through an object only creates an instance attribute that hides the shared one.

```python
# college.py - shared and separate data
class Student:
    college = "Patan Campus"          # class attribute
    count = 0

    def __init__(self, name):
        self.name = name              # instance attribute
        Student.count += 1

a = Student("Sita")
b = Student("Ram")
Student.college = "City College"      # change for all
print(a.name, "-", a.college)
print(b.name, "-", b.college)
print("Students:", Student.count)
```

```text
Sita - City College
Ram - City College
Students: 2
```

Each student has a separate `name`, but one change to `college` is seen by both. `count` is common to all, so it counts every object created. Instance attributes suit data that differs, such as a name or roll number. Class attributes suit common data, such as a rate or a counter. A list for each object must be created in `__init__`; in the class body it would be shared by all.

**Q10.** Marking points: custom exception defined (1 mark); hierarchy with `BaseException`, `Exception` and at least two children (1 mark); a parent in `except` catches its children (1 mark); program with class, `raise` and `try`/`except`, and output (2 marks).

Model answer: A custom exception is an exception class written by the programmer, by inheriting from `Exception` or one of its children. It gives an error of our own program a clear name.

All exceptions are classes in one tree. At the top is `BaseException`. Its child `Exception` is the parent of nearly all ordinary errors: `ValueError`, `TypeError`, `ArithmeticError` (parent of `ZeroDivisionError`) and `LookupError` (parent of `IndexError` and `KeyError`). `KeyboardInterrupt` is outside `Exception`. The tree matters because `except LookupError` catches a `KeyError` too: a child object is also an object of its parent class.

```python
# age_check.py - raise and catch a custom exception
class AgeError(Exception):
    """The age is below the limit."""

def check_age(text):
    age = int(text.strip())           # typed text to a number
    if age < 18:
        raise AgeError(f"{age} is below 18")
    return age

for typed in [" 20 ", " 15 "]:
    try:
        print("Accepted:", check_age(typed))
    except AgeError as e:
        print("Refused:", e)
```

```text
Accepted: 20
Refused: 15 is below 18
```

The text is cleaned with `strip()` and converted with `int()`, because typed input is always a string (Unit 1). For 15, `raise` creates an `AgeError` object and leaves the function at once. The `except` block receives the object as `e`, and printing it shows the message. The program continues normally.

**Q11.** Marking points: the four scopes in order (2 marks); `global` (1 mark); `nonlocal` (1 mark); example with output (1 mark).

Model answer: The scope of a name is the part of the program where it can be used. When Python meets a name, it searches four scopes in order and uses the first match: **Local** (the running function), **Enclosing** (the outer function, if the function is nested), **Global** (the top level of the file) and **Built-in** (names such as `print`). If the name is nowhere, Python raises a NameError.

Reading an outer variable needs no keyword. But an assignment inside a function creates a local variable. `global x` makes the assignment change the global `x`. `nonlocal x` makes it change the `x` of the enclosing function, which must already exist.

```python
# visits.py - global and nonlocal together
total = 0

def make_gate(name):
    count = 0
    def enter():
        nonlocal count
        global total
        count += 1
        total += 1
        print(name, count, "of", total)
    return enter

north = make_gate("North")
south = make_gate("South")
north()
north()
south()
```

```text
North 1 of 1
North 2 of 2
South 1 of 3
```

In `enter()`, `name` is found in the enclosing scope and `print` in the built-in scope. `count` belongs to each call of `make_gate()`, so each gate counts separately. `total` is global, so it counts all visitors. Without the two declarations, `count += 1` would make `count` local and raise an UnboundLocalError. `global` should be used rarely, because functions that change shared data are hard to test.

**Q12.** Marking points: module defined, with a benefit (1 mark); module file with functions (2 marks); three import forms (1½ marks); correct output (½ mark).

Model answer: A module is a Python file whose functions, classes and variables can be used by other programs through `import`. The module's name is the file name without `.py`. Modules avoid copying: a correction in one file reaches every program that uses it. They also divide a long program into parts with clear names.

```python
# temperature.py - a conversion module
def to_f(c):
    """Celsius to Fahrenheit."""
    return c * 9 / 5 + 32

def to_c(f):
    """Fahrenheit to Celsius."""
    return (f - 32) * 5 / 9

if __name__ == "__main__":
    print(to_f(100) == 212, to_c(212) == 100)
```

```text
True True
```

```python
# weather.py - three ways to import, in the same folder
import temperature
import temperature as t
from temperature import to_c

print(temperature.to_f(30))
print(t.to_f(0))
print(to_c(98.6))
```

```text
86.0
32.0
37.0
```

`import temperature` needs the module name before each function, which shows clearly where it comes from. `import temperature as t` gives a shorter name. `from temperature import to_c` brings in one function, used without a prefix. A fourth form, `from temperature import *`, brings in all names, but it may replace names of our own, so it is avoided.

Python looks for the module first in the folder of the program, so both files are saved together. The code under `if __name__ == "__main__":` is a test. It runs when `temperature.py` is run directly, but not when it is imported, because then `__name__` is `"temperature"`.

**Q13.** Marking points:

- Inheritance defined, with parent and child, and the benefit of reuse (2 marks).
- Types: single, multilevel, hierarchical, multiple (and hybrid), each with a shape or example (2 marks).
- Overriding and `super()` explained (2 marks).
- Program with a base class, two derived classes and correct output (3 marks).
- Polymorphism pointed out in the program (1 mark).

Model answer: Inheritance means building a new class from an existing one. The existing class is the base or parent class; the new class is the derived or child class. We write `class Child(Parent):`. The child gets all attributes and methods of the parent and may add its own. The main benefit is reuse: common code is written once, so a correction in the parent reaches every child. Inheritance fits an "is a" relation: a teacher is an employee.

Types of inheritance:

| Type | Shape |
|---|---|
| Single | one parent, one child |
| Multilevel | parent, child, grandchild |
| Hierarchical | one parent, several children |
| Multiple | one child with two or more parents, `class C(A, B)` |
| Hybrid | a mixture of these |

In multiple inheritance, Python searches the classes in a fixed order, the method resolution order (MRO): the class itself, then its parents from left to right. All searches end at `object`.

Method overriding means the child defines a method that the parent already has. For a child object, Python looks in the child first, so the child's version is used. `super()` gives access to the parent's version. It is used most often in `__init__`: if a child has its own `__init__`, the parent's does not run by itself, so the child calls `super().__init__(...)` to store the common data.

```python
# payroll.py - inheritance, overriding, super() and polymorphism
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def pay(self):
        return self.salary

class Teacher(Employee):
    def __init__(self, name, salary, allowance):
        super().__init__(name, salary)
        self.allowance = allowance

    def pay(self):
        return super().pay() + self.allowance

class PartTimeTeacher(Teacher):
    def __init__(self, name, periods, rate):
        super().__init__(name, 0, 0)
        self.periods = periods
        self.rate = rate

    def pay(self):
        return self.periods * self.rate

staff = [Employee("Maya", 30000), Teacher("Hari", 45000, 5000),
         PartTimeTeacher("Gita", 40, 600)]
for person in staff:
    print(f"{person.name:<6}Rs {person.pay():>9,.2f}")
```

```text
Maya  Rs 30,000.00
Hari  Rs 50,000.00
Gita  Rs 24,000.00
```

`Teacher` is a child of `Employee`, and `PartTimeTeacher` is a child of `Teacher`, so this is multilevel inheritance. `Teacher.pay()` extends the parent's method: 45,000 + 5,000 = 50,000. `PartTimeTeacher.pay()` replaces it: 40 × 600 = 24,000. The attribute `name` is stored by `Employee.__init__`, which both children reach through `super()`.

The loop shows polymorphism. The one call `person.pay()` works for every object, and each class answers in its own way. The loop has no `if` to test the kind of employee. If the college adds a new kind, we write one new class with a `pay()` method, and the loop stays the same.

**Q14.** Marking points:

- Iterator and iterable defined; `__iter__`, `__next__`, `StopIteration` (2 marks).
- `for` loop: `iter()` once, `next()` repeatedly, stop at StopIteration (2 marks).
- Generator, `yield`, pausing (2 marks).
- Both programs correct, with aligned output (3 marks).
- Comparison (1 mark).

Model answer: An iterable is an object from which `iter()` can get an iterator, such as a list or a string. An iterator is an object that gives its items one at a time and remembers its place. It follows the iterator protocol, two special methods: `__iter__()` returns the iterator, and `__next__()` returns the next item, or raises `StopIteration` when no items are left.

A `for` loop uses this protocol. For `for x in data:`, Python first calls `iter(data)` once. Before each pass it calls `next()` on the iterator and stores the result in `x`. When `StopIteration` is raised, the loop ends quietly and the program continues after it. So a `for` loop works with any class that has these methods.

A generator is an iterator made by a function that contains `yield`. Calling the function does not run its body; it returns a generator. Each `next()` runs the body up to the next `yield`, which gives a value and pauses the function. The local variables are kept, and the next call continues from the same point. When the function ends, Python raises `StopIteration` by itself.

```python
# squares.py - the same squares in two ways
class Squares:
    def __init__(self, n):
        self.n = n
        self.i = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        self.i += 1
        return self.i ** 2

def squares(n):
    for i in range(1, n + 1):
        yield i ** 2

print(f"{'n':>3}{'class':>8}{'generator':>11}")
for i, (a, b) in enumerate(zip(Squares(4), squares(4)), start=1):
    print(f"{i:>3}{a:>8}{b:>11}")
```

```text
  n   class  generator
  1       1          1
  2       4          4
  3       9          9
  4      16         16
```

`zip()` takes one item from each iterator in turn, and the widths in the f-strings line up the columns (Unit 1). Both give the same values.

Comparison: the class needs `__init__`, `__iter__` and `__next__`, and it must store its own place in `self.i`. The generator needs three lines, because Python keeps the place and raises `StopIteration` for us. Both are lazy: they compute one value when it is asked for, so they use little memory even for a very large `n`. Both can be used only once; for a second pass we must create a new one. A generator is usually the better choice. A class is better when the object also needs other methods. If the values are needed many times, or by index, a list is better than both.

**Q15.** Marking points:

- (a) Three errors with their effects: shared `guests` list, `beds` not stored, missing `self` (4 marks).
- (b) Judgement with a reason, and an exception suggested (2 marks).
- (c) Corrected `Room` with `RoomFull`, `ACRoom` using inheritance, correct output (4 marks).

Model answer: (a) First, `guests = []` is in the class body, so it is a class attribute: one list shared by all rooms. A guest added to room 101 would also appear in room 102. It must be created in `__init__` with `self.guests = []`. Second, `beds = beds` only assigns a local variable to itself. Nothing is stored in the object, so `self.beds` raises an AttributeError. It must be `self.beds = beds`. Third, `add(name)` has no `self`. The call `r1.add("Ram")` passes the object and the name, so Python raises `TypeError: Room.add() takes 1 positional argument but 2 were given`. This is the error the junior sees first; the others appear only after it is fixed.

(b) The silence is a bad design. If a room is full, the guest is not added, but the caller thinks the booking worked, and the guest arrives to find no bed. Returning False is a little better, but the caller can still forget to check it. Raising a custom exception is best here: it cannot be ignored by accident, its name explains the problem, and it can carry a message with the room number.

(c)

```python
# hostel_fixed.py - corrected classes
class RoomFull(Exception):
    """No free bed in the room."""

class Room:
    rent = 6000                          # shared by all normal rooms

    def __init__(self, number, beds):
        self.number = number
        self.beds = beds
        self.guests = []                 # a new list for each room

    def add(self, name):
        if len(self.guests) >= self.beds:
            raise RoomFull(f"room {self.number} is full")
        self.guests.append(name)

class ACRoom(Room):
    rent = Room.rent + 2000              # override the class attribute

r1 = Room(101, 2)
r2 = ACRoom(102, 3)
for name in ["Ram", "Hari", "Shyam"]:
    try:
        r1.add(name)
    except RoomFull as e:
        print(name, "not added:", e)
        r2.add(name)
for r in [r1, r2]:
    print(r.number, r.guests, "Rs", r.rent)
```

```text
Shyam not added: room 101 is full
101 ['Ram', 'Hari'] Rs 6000
102 ['Shyam'] Rs 8000
```

Each room now has its own guest list. `ACRoom` inherits `__init__` and `add()` and overrides only the rent: 6,000 + 2,000 = 8,000. When room 101 is full, the exception tells the caller, which then uses room 102.

## Further reading
- Mark Lutz, *Learning Python* (5th Edition, O'Reilly): the parts on functions and generators (arguments, scopes, iteration), on modules, on classes and OOP, and on exceptions (class-based exceptions).
- Eric Matthes, *Python Crash Course: A Hands-On, Project-Based Introduction to Programming* (2nd Edition, No Starch Press): the material on functions (including storing functions in modules) and on classes (instances, inheritance, importing classes).
- Jamie Chan, *Python: Learn Python in One Day and Learn It Well* (2nd Edition): short, simple explanations of functions, modules and object-oriented programming.
- Mark Lutz, *Python Pocket Reference* (O'Reilly): a quick reference for class statements, special methods and the built-in exceptions.
- The official documentation at docs.python.org: Tutorial, "Classes", "Modules" and "More on Defining Functions"; Library Reference, "Built-in Exceptions" (with the full hierarchy).
