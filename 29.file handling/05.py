with open('story.txt', 'r', encoding='utf-8') as file:
    words = file.read().lower().split()
frequency = {}
for word in words:
    word = word.strip('.,!?;:')
    if word != '':
        frequency[word] = frequency.get(word, 0) + 1
print(frequency)