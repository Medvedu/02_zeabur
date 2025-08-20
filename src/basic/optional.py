def foo(x: int | None = None):
    pass

## End of your code ##
foo(10)
foo(None)
foo()

foo("10")  # expect-type-error


