# Q4: Create a decorator log_arguments that prints the function arguments before calling
# it.

def log_Arguments(func):

    def wrapper(*args , **kwargs) :

        print(f"Function : {func.__name__} called with arguments : {args} and keywords : {kwargs}")

        func(*args , **kwargs)

    return wrapper


@log_Arguments

def add(a , b) :

    return a + b 

result = add(2 , 3)

print("The result is :" , result)

@log_Arguments

def multiply(x , y) :

    return x*y

result2 = multiply(4 , 5)

print("The result is : " , result)


@log_Arguments 

def greet( name , message ="Hello"):

    return f"{message} , {name}"

result3 = greet("Vicky")

print("The result is : " , result3)

result4 = greet("Vicky " , message = "Good Morning")

print("The result is : " , result4)

@log_Arguments
def display(name , age , city) :

    return  (f"{name} , {age} , {city}")


result5 = display("Vicky" , 22 , "pune ")

print("The result is : " , result5)



