import random

word_list = ["python", "hangman", "phincon"]

def select_word():
    return random.choice(word_list)

def display_game_state(secret_word, guessed_letters, wrong_guesses):
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print("\nKata :", display_word.strip())
    print("Salah:", " ".join(wrong_guesses))
    print(f"Sisa nyawa: {6 - len(wrong_guesses)}")

def get_player_guess(guessed_letters):
    while True:
        guess = input("Masukkan huruf: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Input harus 1 huruf!")
        elif guess in guessed_letters:
            print("Huruf sudah ditebak!")
        else:
            return guess

def play_hangman():
    secret_word = select_word()
    guessed_letters = []
    wrong_guesses = []
    max_wrong = 6
    
    print("=== HANGMAN ===")
    
    while len(wrong_guesses) < max_wrong:
        display_game_state(secret_word, guessed_letters, wrong_guesses)
        
        guess = get_player_guess(guessed_letters + wrong_guesses)
        
        if guess in secret_word:
            guessed_letters.append(guess)
            print("Yeahhh!!! Tebakan benar!")
        else:
            wrong_guesses.append(guess)
            print("Huuuu, Tebakan salah!")
        
        if all(letter in guessed_letters for letter in secret_word):
            print(f"\nSelamat! Kamu menebak kata: {secret_word}")
            break
    else:
        print(f"\nGame Over! Kata yang benar adalah: {secret_word}")

play_hangman()