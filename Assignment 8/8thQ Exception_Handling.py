# Q8: Write a program that handles both IndexError and KeyError using a single except block. The
# program should simulate accessing an element in a list and a key in a dictionary and handle both
# exceptions gracefully.

li = [1 , 2 , 3]

d = {'a': 1 , 'b': 2 , 'c': 3}

try:

    print(li[5])

    print(d[z])

except (IndexError , KeyError) as e:

    print(f"An error occurred: {e}")

    print("handling both IndexError and KeyError")

    print("pleas check the index or key you are trying to access")

finally:

    print("Exception handling complete.")

    print("Program continues...")

    print("Thankyou ")

    

