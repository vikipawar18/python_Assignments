
# Q1 Write a program to read entier file .


 #  WAY FIRST
#f = open("readfileOperation.txt", "r")

#print(f.read())

#f.close()

 # WAY SECOND

#with open("readfileOperation.txt", "r") as f :

#    print(f.read())


#  WAY THREE

try:
    f = open("readfileOperation.txt", "r")

    print(f.read())

except:

    pass

finally:

    f.close()

