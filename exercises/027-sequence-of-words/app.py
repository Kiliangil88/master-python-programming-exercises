# Your code here
def sequence_of_words(sequence):
    items = sequence.split(",")
    items.sort()
    return ", ".join(sorted(items))

print(sequence_of_words("without,hello,bag,world"))