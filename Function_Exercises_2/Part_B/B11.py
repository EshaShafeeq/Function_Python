

def is_palindrome(word):
    
    if word == word[:: -1]:
        return True
    else:
        False
        
print(is_palindrome("Madam"))
print(is_palindrome("Lahore"))