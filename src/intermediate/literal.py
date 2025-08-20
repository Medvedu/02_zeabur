from typing import Literal

type Mode = Literal['left', 'right']

def foo(direction: Mode):
    pass

foo("left")
foo("right")

a = "".join(["l", "e", "f", "t"])
foo(a)  # expect-type-error