# Unit 2: Classes, Iterators, Generators, Functions and Modules

## Session 1: The idea of a class (2.1, 2.2)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{class}} is a blueprint: what data a kind of thing has and what it can do. An {{object}} (also called an {{instance}}) is one actual thing made from it.

**2.** A piece of data of an object, such as a price, is an {{attribute}}. A function of an object, such as "sell one plate", is a {{method}}.

**3.** In `"momo".upper()`, the class is {{str}}, the object is {{"momo"}} and the method is {{upper()}}. In Python every value is an {{object}}.

**4.** Design a class from a description: the thing becomes the {{class}}, the nouns become {{attributes}}, the verbs become {{methods}}.

| Description | Class | Attributes | Methods |
|------------------------|----------|----------------------|----------------------|
| Library books: title, copies; borrow, return | `Book` | title, copies | borrow, return |
| Bus: route, seats; book seats, ask free seats | {{Bus}} | route, seats, booked | {{book seats, free seats}} |

**5.** In Python 3, `class Cup:` and `class Cup(object):` are {{the same}}. Every class is {{new-style}}, because it has {{object}} as its root. `Cup.__bases__` gives {{(<class 'object'>,)}}.

**6.** A college has 500 students. How many `Student` classes and how many `Student` objects does its program need? Explain.

::: answer 3
One `Student` class and 500 `Student` objects. All students have the same kinds of data, so one plan is enough, but each student has different values.
:::

## Session 2: Writing a class (2.3)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `__init__` runs automatically when {{an object is created}}. `self` is {{the object the method is working on}}.

**2.** Complete `book.py`:

```python
class Book:
    def __init__({{self}}, title, copies=1):
        {{self.title}} = title
        self.copies = copies

b1 = Book("Learning Python", 3)
b2 = Book("Muna Madan")
print(b2.title, b2.copies)   # prints: {{Muna Madan 1}}
```

**3.** In `Book("Muna Madan")`, `self` is {{the new object}}, passed by {{Python}}, and `copies` takes its {{default}} value, 1.

**4.** Number the steps of `Book("Learning Python", 3)` in order: {{3}} the values are stored in the object · {{1}} a new, empty object is made · {{4}} `b1` refers to it · {{2}} `__init__` runs with the object as `self`.

**5.** Match each line with the last line of its error.

| Code | Error |
|------------------------------|-----------------------------|
| `b = Book()` | {{TypeError: missing 1 required positional argument}} |
| `b.author` | {{AttributeError: no attribute 'author'}} |

**6.** `b = Book` (no brackets) {{gives the class a second name}}; `b = Book("Muna Madan")` {{makes an object}}.

**7.** What goes wrong if you write `title = title` instead of `self.title = title` in `__init__`?

::: answer 3
`title = title` only gives the local variable its own value again. Nothing is stored in the object, so `b.title` later raises an AttributeError.
:::

## Session 3: Shared data, and what self is (2.3, 2.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A {{class attribute}} is written in the class body and shared by all objects. An {{instance attribute}} belongs to one object.

**2.** Reading `b1.fine_per_day`: Python looks in the {{object}} first, then in the {{class}}. Assigning `b1.fine_per_day = 2` always writes in the {{object}}.

**3.** Complete the trace (`class Book: fine_per_day = 5`).

| You type | `b1.fine_per_day` | `b2.fine_per_day` | `Book.fine_per_day` |
|--------------------------|----------------------|----------------------|----------------------|
| `b1, b2 = Book(), Book()` | 5 | 5 | 5 |
| `Book.fine_per_day = 10` | {{10}} | {{10}} | {{10}} |
| `b1.fine_per_day = 2` | {{2}} | {{10}} | {{10}} |

**4.** In `member.py`, the counter is changed with {{Member.total}} `+= 1`. `self.total += 1` would {{create an instance attribute}}, and `Member.total` would stay {{0}}.

**5.** `items = []` in the class body is {{one list shared by all objects}}. Repair: write {{self.items = []}} in `__init__`.

**6.** `c.fill("tea")` means {{Cup.fill(c, "tea")}}. `print(c)` calls the special method {{`__str__`}}, which must {{return}} a string.

**7.** All canteen items share one VAT rate, but each has its own price. Which is a class attribute and which an instance attribute? Why?

::: answer 3
VAT is a class attribute: all items share one value, and it is changed in one place. The price is an instance attribute, because it differs for each item.
:::

## Session 4: Methods that protect data (2.4)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `ram.deposit(500)` written through the class is {{Wallet.deposit(ram, 500)}}.

**2.** Complete `pay()` from `wallet.py`:

```python
    def pay(self, amount):
        if amount > {{self.balance}}:
            return {{False}}
        self.balance -= amount
        return True
```

**3.** Inside `buy()`, the line {{self.pay(price)}} calls another method of the same object.

**4.** Output of `wallet.py`: `sita = Wallet("Sita", 200)`, then `sita.buy("momo", 180)` leaves Sita with {{Rs 20.00}}. `ram = Wallet("Ram")` cannot afford momo until `ram.deposit(500)`; then he has {{Rs 320.00}}.

**5.** Keeping the data and the rule together, and changing data only through methods, is {{encapsulation}}. Using an object by what it does, not how, is {{abstraction}}.

**6.** In the `Sim` class, `rate = 2` is marked {{S}} (shared), and `owner`, `balance` are marked {{O}} (one per object). The test prints `True False`, then `True`, then {{Sita: Rs 30}} and {{Ram: Rs 80}}.

**7.** `self._balance` with one underscore means {{"internal: use my methods"}}; it is a request, not a {{lock}}.

**8.** Why is `sita.pay(50)` better than `sita.balance -= 50`?

::: answer 3
`pay()` checks the balance first, so a payment can never make it negative. `sita.balance -= 50` skips the check, and if the rule changes, every such line must be found and corrected.
:::

## Session 5: Inheritance (2.5)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Inheritance}} lets a new class take the attributes and methods of an existing class. The existing class is the {{parent}} (base class); the new one is the {{child}} (derived class).

**2.** A child that defines a method with the same name as its parent is {{overriding}} it. {{super()}} gives access to the parent's version.

**3.** Complete `Student` from `people.py`:

```python
class Student(Person):
    def __init__(self, name, phone, roll):
        {{super().__init__(name, phone)}}
        self.roll = roll
```

**4.** Which class's code runs? (`s` is a `Student`, `t` is a `Teacher`)

| Call | Class whose code runs | Output |
|------------------|------------------|----------------------------|
| `s.introduce()` | Student | `I am Sita, roll 12` |
| `s.contact()` | {{Person}} | {{Sita: 9841000001}} |
| `t.introduce()` | {{Teacher}} | `Namaste, I teach here. My name is Hari` |

**5.** If the child has its own `__init__` and forgets `super().__init__(name)`, `Student("Sita", 12).name` gives an {{AttributeError}}.

**6.** "Is a" → {{inherit}}; "has a" → {{store one object inside another}}. A car and its engine: {{store}}.

**7.** Name the five types of inheritance: {{single}}, {{multilevel}}, {{hierarchical}}, {{multiple}}, {{hybrid}}.

**8.** In ConcepTest 3, why does `Teacher().show()` print `I am a teacher`, although `show()` is written in `Person`?

::: answer 3
`self` is still the `Teacher` object. `self.role()` looks in `Teacher` first and finds its own `role()`, so the child's version runs.
:::

## Session 6: Polymorphism (2.6)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** {{Polymorphism}} means the same call works on objects of different classes, each in its own way. {{Duck typing}} means Python checks only that the object has the method, not its class.

**2.** Complete the output of `checkout(method, 500)`:

| Class | `fee(500)` | Printed total |
|--------------|-------------|---------------|
| `Cash` | 0 (inherited) | `Rs 500.00` |
| `Card` | {{10}} | {{Rs 510.00}} |
| `PhoneWallet` | {{5}} | {{Rs 505.00}} |
| `Coupon` | {{-50}} | {{Rs 450.00}} |

**3.** `Coupon` is not a child of `Payment`, yet it works, because it has {{name}} and {{fee()}}.

**4.** To add `BankTransfer`, you write {{one new class}} and change {{nothing}} in `checkout()`.

**5.** Giving `+` a meaning for your own class is {{operator overloading}}. `a + b` calls {{`a.__add__(b)`}}; `len(a)` calls {{`a.__len__()`}}.

**6.** If a class has two methods named `total`, {{the second replaces the first}}. Instead, use one method with a {{default value}} (or `*args`).

**7.** Differentiate between method overriding and method overloading. Which one does Python support directly?

::: answer 3
Overriding: a child redefines a parent's method, and the child's version is used. Overloading: several methods with the same name but different parameters. Python supports overriding; a second definition replaces the first.
:::

## Session 7: Exception classes; iterators (2.7, 2.8)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** `KeyError` and `IndexError` are children of {{LookupError}}; `ZeroDivisionError` is a child of {{ArithmeticError}}. `except LookupError` also catches {{every child}} of it.

**2.** A custom exception inherits from {{Exception}}, not from `BaseException`.

**3.** Complete `wallet_errors.py`:

```python
class WalletError({{Exception}}):
    """Parent of all wallet errors."""

class LowBalance({{WalletError}}):
    def __init__(self, need, have):
        super().__init__(f"need Rs {need}, have Rs {have}")
        self.short = need - have
```

**4.** In the `except` lines, write the {{child}} (`LowBalance`) before the {{parent}} (`WalletError`), because Python uses the first that fits.

**5.** Trace with `it = iter(["momo", "tea"])`:

| Call | Result |
|----------------|--------------------|
| `next(it)` | `'momo'` |
| `next(it)` | {{'tea'}} |
| `next(it)` | {{StopIteration}} |
| `next(["momo"])` | {{TypeError: not an iterator}} |

**6.** A `for` loop calls {{iter()}} once, then {{next()}} before every pass. An iterator class needs the methods {{`__iter__`}} and {{`__next__`}}.

**7.** After `for n in c:` with `c = Countdown(3)`, why does `list(c)` give `[]`?

::: answer 3
An iterator goes forward only. After the loop, `c.now` is 0, so `c` is used up and gives no more items. A new `Countdown(3)` object starts again.
:::

## Session 8: Generators; functions and parameters (2.9 – 2.11)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** A function that contains {{yield}} is a generator function. Calling it {{does not run the body}}; it returns a {{generator}}.

**2.** `yield` gives one value and {{pauses}} the function; local variables are {{kept}}.

**3.** Write the output of `cook.py` in order:

| Line printed |
|---------------------------|
| `Nothing cooked yet` |
| {{  cooking momo}} |
| {{Serve momo}} |
| {{  cooking thukpa}} |
| {{Serve thukpa}} |
| {{  kitchen closed}} |

**4.** Computing a value only when it is needed is {{lazy evaluation}}. `sum(n * n for n in range(1, 5))` gives {{30}}.

**5.** In `actions = {"+": add}`, `add` without brackets is {{the function itself}}; `add(500, 180)` {{calls it}} and gives 680.

**6.** For `def bill(amount, *, discount=0)`, `bill(1000, 100)` gives a {{TypeError}}. Correct call: {{bill(1000, discount=100)}}.

**7.** State one difference between `return` and `yield`.

::: answer 2
`return` ends the function and gives one value; `yield` pauses it, keeps its local variables, and can give many values, one per `next()`.
:::

## Session 9: Variable arguments, scope, modules (2.12 – 2.14)

Name: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_

**1.** In a definition, `*args` collects extra positional arguments into a {{tuple}}, and `**kwargs` collects extra keyword arguments into a {{dictionary}}. In a call, the stars {{spread}}.

**2.** For `def f(a, *args, **kwargs)` and `f(1, 2, 3, x=4)`: `a` = {{1}}, `args` = {{(2, 3)}}, `kwargs` = {{`{'x': 4}`}}.

**3.** LEGB is the search order {{Local}}, {{Enclosing}}, {{Global}}, {{Built-in}}. {{nonlocal x}} makes assignment change the outer function's `x`; {{global x}} the file's `x`.

**4.** Output of `scope_demo.py`:

| Line | Output |
|------|-------------------------|
| 1 | `enclosing` |
| 2 | {{changed by nonlocal}} |
| 3 | {{changed by nonlocal}} |
| 4 | {{changed by global}} |

**5.** A {{module}} is a `.py` file whose names other programs can import. `sale.py` prints `Subtotal: 250` and `With VAT:` {{282.5}}.

**6.** `__name__` is {{`"__main__"`}} in the file you run and {{"canteen"}} in the imported `canteen.py`. After `import canteen as c`, `c.with_vat(100)` gives {{113.0}}.

**7.** Why does the test in `canteen.py` not run when `sale.py` imports it?

::: answer 3
In an imported file, `__name__` is the module's name, `"canteen"`, not `"__main__"`. So the `if __name__ == "__main__":` block is skipped; it runs only when `canteen.py` itself is run.
:::
