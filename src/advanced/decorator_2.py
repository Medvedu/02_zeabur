from collections.abc import Callable

def decorator[T: Callable](message: str) -> Callable[[T], T]:
    pass

@decorator(message="x")
def foo(a: int, *, b: str) -> None:
    pass


@decorator  # expect-type-error
def bar(a: int, *, b: str) -> None:
    pass


foo(1, b="2")
foo(1, "2")  # expect-type-error
foo(a=1, e="2")  # expect-type-error
decorator(1)  # expect-type-error
