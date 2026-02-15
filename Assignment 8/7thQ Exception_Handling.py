# Q7: Write a function that calls another function which raises an exception. In the outer function,
# catch that exception and raise a new exception with additional information, preserving the
# original exception.

def inner_function():

    raise ValueError("An error occurred in the inner function")

def outer_function():

    try:
        inner_function()

    except ValueError as e:

        raise RuntimeError("Outer function encountered an error") from e
    
try:

    outer_function()

except RuntimeError as e:

    print(f"Caught an Exception: {e}")

    print(f"Original Exception: {e.__cause__}")

    print(f"Traceback: {e.__traceback__}")

import traceback

traceback.print_exc()

