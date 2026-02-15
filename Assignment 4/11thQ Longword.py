# Q. 11. Write a function filter_long_words() that takes a list of words and an integer n and returns
# the list of words that are longer than n.


def filter_long_words(words, n):
   
    long_words = []

    
    for word in words:
        
        if len(word) > n:
            long_words.append(word)

   
    return long_words


list1 = input("Enter words separated by spaces: ").split()


n = int(input("Enter the minimum length: "))


result = filter_long_words(list1, n)


print("Words longer than", n, ":", result)
