from src.calc.module import foo

def use_foo():
    result = foo(2, 3)
    print(f"foo(2, 3) = {result}")

if __name__ == "__main__":
    use_foo()
