from typing import Any, overload, Self


class Descriptor:
    @overload
    def __get__(self, instance: None, owner: type) -> Self:
        pass

    @overload
    def __get__(self, instance: Any, owner: type) -> str:
        pass

    def __get__(self, instance: Self, owner: type) -> Self | str:
        pass


class TestClass:
    a = Descriptor()


def descriptor_self(x: Descriptor) -> None:
    pass


def string_value(x: str) -> None:
    pass


descriptor_self(TestClass.a)
string_value(TestClass().a)
descriptor_self(TestClass().a)  # expect-type-error
string_value(TestClass.a)  # expect-type-error