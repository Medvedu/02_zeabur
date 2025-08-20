from collections.abc import Generator


def gen() -> Generator[int, str, None]:
    pass

from typing import assert_type

generator = gen()
assert_type(next(generator), int)
generator.send("sss")
generator.send(3)  # expect-type-error

