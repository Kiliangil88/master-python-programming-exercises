# Your code here
def number_of_uppercase(sentence):
    counts = {"UPPERCASE": 0, "LOWERCASE": 0}
    for i in sentence: 
        if i.isupper():
            counts["UPPERCASE"] += 1
        if i.islower():
            counts["LOWERCASE"] += 1
    return counts
print(number_of_uppercase("Hello world!"))