

def count_vowels(text):
    vowels_count = 0
    
    for letters in text:
        if letters in "aeiou":
            vowels_count += 1
            
    return vowels_count
        
print(count_vowels("hiiiiiiii"))