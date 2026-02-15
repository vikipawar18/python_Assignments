# 6.      Package imports. Finally, import your file from a package. Create a subdirectory
# called mypkg nested in a directory on your module import search path, move
# the mymod.py module file you created in exercises 2 or 4 into the new directory, and try to
# import it with a package import of the form: import mypkg.mymod.


from mymod import countname , countlines , test

fname = "count_Line.txt"

test(fname)


