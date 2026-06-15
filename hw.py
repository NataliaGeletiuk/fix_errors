
def greet(name):
    return f"Hello, {name}"
print(greet(name="Ann"))


def total(*args):
    return sum(*args)

def wrapper(values):
    return total(values)
print(wrapper([1, 2, 3]))


def greet(name, punctuation="!"):
    return "Hi, " + name + punctuation
def greet_with_options(name, **kwargs):
    return greet(name, **kwargs)
print(greet_with_options("Bob", punctuation="???"))

def show(**kwargs):
    print(kwargs)



def add_item(x, items=None):
    if items is None:
        items = []
    items.append(x)
    return items

print(add_item(1))
print(add_item(2))
