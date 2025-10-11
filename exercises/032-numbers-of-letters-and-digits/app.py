# Your code here
def letters_and_digits(sentence):
    letters = 0
    digits = 0
    auxiliar = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    for x in sentence:
        if x in auxiliar:
            digits += 1
        elif type(x) == str:
            letters += 1 
                
    return f"letters {letters}", f"digits {digits}"
print(letters_and_digits("hello world! 123"))

def letters_and_digits(sentence):
    letters = 0
    digits = 0
    for x in sentence:
        if x.isdigit():
            digits += 1
        elif x.isalpha(): 
            letters += 1
    return f"letters {letters}", f"digits {digits}"
print(letters_and_digits("hello world! 123"))