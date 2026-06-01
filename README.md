# Django Signals Assignment

## Question 1: Are Django signals executed synchronously or asynchronously by default?

### Answer

Django signals are executed synchronously by default.

### Proof

In the signal receiver:

```python
time.sleep(5)
```

In the view:

```python
print("Before save")
Order.objects.create(name="Sync Test")
print("After save")
```

Output:

```text
Before save
SIGNAL START
(wait 5 seconds)
SIGNAL END
After save
```

Since the caller waits for the signal to complete before printing "After save", signals are synchronous.

---

## Question 2: Do Django signals run in the same thread as the caller?

### Answer

Yes, Django signals run in the same thread as the caller by default.

### Proof

Caller:

```python
print("Caller Thread ID:", threading.get_ident())
```

Signal:

```python
print("Signal Thread ID:", threading.get_ident())
```

Output:

```text
Caller Thread ID: 12345
Signal Thread ID: 12345
```

Both thread IDs are identical.

---

## Question 3: Do Django signals run in the same database transaction as the caller?

### Answer

Yes, Django signals run in the same database transaction as the caller by default.

### Proof

```python
with transaction.atomic():
    Order.objects.create(name="Transaction Test")
    raise Exception("Force rollback")
```

The signal creates a SignalLog record.

Result:

```text
Orders=0
SignalLogs=0
```

Both records are rolled back, proving they are part of the same transaction.

---

## Running the Project

Install dependencies:

```bash
pip install django
```

Apply migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

Run server:

```bash
python manage.py runserver
```

Test URLs:

```text
http://127.0.0.1:8000/sync/
http://127.0.0.1:8000/thread/
http://127.0.0.1:8000/transaction/
```


## Custom Classes in Python

### Rectangle Class

File: `rectangle.py`

Requirements satisfied:

1. Rectangle requires `length` and `width` during initialization.
2. Rectangle instances are iterable.
3. Iteration returns:

```python
{'length': 10}
{'width': 5}
```

Implementation:

```python
class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {"length": self.length}
        yield {"width": self.width}
```
