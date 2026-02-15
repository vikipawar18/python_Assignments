# 13. Write a program to accept string/sentences from the user till the user enters “END” to. Save
# the data in a text file and then display only those sentences which begin with an uppercase
# alphabet.

with open("user_sentences.txt", "w") as f :

    while True :

        sentence = input("Enter a sentence (or type 'end' to stop) : ")

        if sentence.lower() == "end" :

            break

        f.write(sentence +"\n")

with open("user_sentences.txt" , "r") as f :

    print("\nsentence beginning with uppercase alphabate : \n")

    for line in f :

        if line[0].isupper() :

            print(line , end=" ")

f.close()
