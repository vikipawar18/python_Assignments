#Q. 7. Write a version of a palindrome recognizer that also accepts phrase palindromes such as
#&quot;Go hang a salami I&#39;m a lasagna hog.&quot;, &quot;Was it a rat I saw?&quot;, &quot;Step on no pets&quot;, &quot;Sit on a potato
#pan, Otis&quot;, &quot;Lisa Bonet ate no basil&quot;, &quot;Satan, oscillate my metallic sonatas&quot;, &quot;I roamed under it as
#a tired nude Maori&quot;, &quot;Rise to vote sir&quot;, or the exclamation &quot;Dammit, I&#39;m mad!&quot;. Note that
#punctuation, capitalization, and spacing are usually ignored.

import string

def is_palindrome(phrase):
    
    phrase = phrase.lower()

    
    cleaned = "".join(ch for ch in phrase if ch.isalnum())

    
    return cleaned == cleaned[::-1]



text = input("Enter a phrase: ")

if is_palindrome(text):
    
    print("This is a palindrome!")
else:
    print("This is not a palindrome.")
