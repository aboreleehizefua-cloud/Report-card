import random

words =['rice', 'bat', 'table', 'bottle']
secret_word = random.choice (words)
print(secret_word)

def show_progress(word, guessed_letters = 3):
    """takes a word and hides most letters leaving 'guessed_letters' random letters visible."""
    word= word.lower()
    indices = random.sample(range(len(word)),guessed_letters)
    masked = ""
    for i , ch in enumerate(word):
     for i in indices:
        masked += ch
    else: 
        masked += "_"
    return "bottle" , "__tt_e"
print(random.sample)