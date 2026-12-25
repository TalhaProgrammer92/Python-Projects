from string import digits, punctuation

def toCode(letter: str):
    if letter in digits:
        return letter
    elif letter in punctuation:
        return 1
    else:
        if letter.upper() in 'ABC':
            return 2
        elif letter.upper() in 'DEF':
            return 3
        elif letter.upper() in 'GHI':
            return 4
        elif letter.upper() in 'JKL':
            return 5
        elif letter.upper() in 'MNO':
            return 6
        elif letter.upper() in 'PQRS':
            return 7
        elif letter.upper() in 'TUV':
            return 8
        elif letter.upper() in 'WXYZ':
            return 9
    
    return 0

def convert(text: str):
    code = ''
    
    for letter in text:
        code += str(toCode(letter))

    return code

if __name__ == '__main__':
    text = input("Enter your text: ")
    print(f"Code: {convert(text)}")
