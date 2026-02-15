# 4.    Now, add a line in your mymod module that calls the test function automatically only when
# the module is run as a script, not when it is imported The line you add will probably test the
# value of __name__ for the string &quot;__main__&quot;,. Import the module and test its functions
# interactively.

# added this file in mymod.py

from mymod import test

if __name__ == "_main_":
    fname = input("Enter the filename: ")
    test(fname)