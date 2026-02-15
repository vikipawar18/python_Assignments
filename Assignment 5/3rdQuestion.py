#3. Test your mymod module from Exercise 2 interactively, by using from to load the exports
#directly, first by name, then using the from* variant to fetch everything.

# part a
from mymod import countname, countlines, test
print('''1. Count characters
2. Count Lines
3. Count characters and lines
''')
n = int(input("Enter choice(1/2/3): "))
fname = input("Enter the filename: ")
if n == 1:
    countname(fname)
elif n== 2:
    countlines(fname)
else:
    test(fname)