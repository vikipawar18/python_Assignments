# Q5. Create a log_method_call decorator that logs method name when called from a
# class.
# [Hint: func.__name__ may be used to return calling method name]

def log_method_call(func):

    def wrapper(*args, **kwargs):

        print(f"Method '{func.__name__}' is called.")

        return func(*args, **kwargs)
    
    return wrapper

class ExampleClass:
 
    @log_method_call
    def example_method(self):

        print("Inside example_method")



obj = ExampleClass()

obj.example_method()



