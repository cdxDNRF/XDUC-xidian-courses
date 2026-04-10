import random

# 常量设置
MAX_ATTEMPTS = 8
ALL_LETTERS = set('abcdefghijklmnopqrstuvwxyz')

# 读取单词文件
with open('words.txt', 'r') as file:
    word_list = [line.strip() for line in file]

def choose_word(word_list):
    return random.choice(word_list)

def display_progress(word, guessed_letters):
    display = ''
    for letter in word:
        if letter in guessed_letters:
            display += letter
        else:
            display += '_'
    return display

def play_hangman():
    secret_word = choose_word(word_list)
    guessed_letters = set()
    available_letters = ALL_LETTERS.copy()
    attempts_left = MAX_ATTEMPTS

    print("Welcome to Hangman!")
    print("我选择了一个包含", len(secret_word), "个字母的单词.")
    print(secret_word)
    
    while attempts_left > 0 and '_' in display_progress(secret_word, guessed_letters):
        print("\n当前猜出:", display_progress(secret_word, guessed_letters))
        print("可用字母:", ', '.join(available_letters))
        print("还剩:", attempts_left)
        
        guess = input("猜一个字母: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("不对哦，请输入一个字母.")
            continue
        
        if guess in guessed_letters:
            print("你已经猜过一次这个字母了.")
            continue
        
        guessed_letters.add(guess)
        available_letters.discard(guess)
        
        if guess in secret_word:
            print("猜对了!")
        else:
            attempts_left -= 1
            print("猜错了.")
        
        print("已经猜过的字母:", ', '.join(guessed_letters))
    
    if '_' not in display_progress(secret_word, guessed_letters):
        print("猜对了:", secret_word)
    else:
        print("非常抱歉，猜测次数已经用完了，所猜单词是:", secret_word)

if __name__ == "__main__":
    play_hangman()