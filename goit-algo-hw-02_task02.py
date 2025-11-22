from collections import deque

def is_palindrome(text):
    
    text = text.lower().replace(" ", "")

    chars = deque(text)


# порівнюємо символи з обох кінців черги
    while len(chars) > 1:
        left = chars.popleft()
        right = chars.pop()

        if left != right:
            return False
        
    return True

def main():
    print("= Перевірка паліндрому =")
    user_input = input("Будь-ласка введіть рядок: ")

    if is_palindrome(user_input):
        print("Це паліндром!")
    else:
        print("Це не паліндром.")


if __name__ == "__main__":
    main()
    
        