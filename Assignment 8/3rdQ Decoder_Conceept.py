# Q3. Create a decorator called greet_decorator that prints &quot;Hello!&quot; before calling the
# actual function.

def greet_Decorator(func):

    def wrapping() :

        print(" Hello..")

        func()

    return wrapping

@greet_Decorator
def calling_Function():

    print("Good Morning Vicky :")


hello = greet_Decorator(calling_Function())

print(hello)