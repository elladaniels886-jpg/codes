#I included a block of code in the password strength function to provide the user with information about the special characters in their password.         
LOWER=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
UPPER=["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
DIGITS=["0","1","2","3","4","5","6","7","8","9"]
SPECIAL=["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", "'", "\"", ",", ".", "<", ">", "?", "/", "\\","`", "~"]
password = ""
def main():
    print("This is a password strength checker")
    print("Please type 'Q' when you want to quit.")
    running = True
    while running:
        password = input("Please enter a password: ")
        if password.lower() == "q":
            print("Thank you")
            running = False
        else:
            score = password_strength(password,min_length=10,strong_length=16)
            print(f"Password strength: {score}/5")
    
def word_in_file(word,filename,case_sensitive=False):
    with open(filename , "r", encoding="utf-8") as file:
        for line in file:
            file_word = line.strip()
            if case_sensitive:
                if word == file_word:
                    return True
            else:
                if word.lower() == file_word.lower():
                    return True
        return False
    
    
def word_has_character(word,character_list):
    for character in word:
        if character in character_list:
            return True
    return False
    
def word_complexity(word):
    complexity = 0
    if word_has_character(word, LOWER):
        complexity += 1
    if word_has_character(word, UPPER):
        complexity += 1
    if word_has_character(word, DIGITS):
        complexity += 1
    if word_has_character(word,SPECIAL):
        complexity += 1
    return complexity
def password_strength(password,min_length=10,strong_length=16):
    
    character_used = []
    if word_has_character(password, UPPER):
        character_used.append("uppercase")
    if word_has_character(password, LOWER):
        character_used.append("lowercase")
    if word_has_character(password, DIGITS):
        character_used.append("digits")
    if word_has_character(password, SPECIAL):
        character_used.append("special characters")
        
    print(f"Your password contains: {character_used}")
        
    
    if word_in_file(password,"wordlist.txt"):
        print("Password is a dictionary word and is not secure.")
        return 0
    elif word_in_file(password,"toppasswords.txt",case_sensitive=True):
        print("Password is a commonly used password and is not secure.")
        return 0
        
    elif len(password) < min_length:
        print("Password is too short and is not secure.")
        return 1
        
    elif len(password) >= strong_length:
        print("Password is long, length trumps complexity this is a good password.")
        return 5
        
    
    complexity = word_complexity(password)
    strength = 1 + complexity
    
    
    return strength
    
if __name__ == "__main__":
    main()
