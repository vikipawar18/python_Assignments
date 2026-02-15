#Q. 10. Write a function find_longest_word() that takes a list of words and returns the length of
#the longest one.


def longest_word(l1):


    word =""

    length = 0 

    for i in l1 :

        if len(i) > length :

            length = len(i)

            word = i

    print("The Longest word is : ", word)

    return length 



in_string = input("Ente the string :")

l1 = in_string.split(" ")

length = longest_word(l1)


print("The length of longest word is : ", length)


