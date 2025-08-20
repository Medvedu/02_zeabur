from typing import Union

def foo(a: Union[int, str], b: Union[int,str]):
    ...

foo(a=1, b="2")
foo(a=[1])  # expect-type-error

