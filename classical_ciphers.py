ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SUBSTITUTION_ALPHABET = "QWERTYUIOPASDFGHJKLZXCVBNM"


def caesar_encrypt(message, shift):
    result = []
    for letter in message:
        if letter in ALPHABET or letter in ALPHABET.lower():
            index = ALPHABET.index(letter.upper())
            result.append(ALPHABET[(index + shift) % 26])
        else:
            result.append(letter)
    return "".join(result)


def caesar_decrypt(message, shift):
    return caesar_encrypt(message, -shift)


def substitute(message, cipher_alphabet):
    cipher_alphabet = cipher_alphabet.upper()
    if len(cipher_alphabet) != 26 or set(cipher_alphabet) != set(ALPHABET):
        raise ValueError("Cipher alphabet must be a permutation of A-Z")
    result = []
    for letter in message:
        if letter in ALPHABET or letter in ALPHABET.lower():
            index = ALPHABET.index(letter.upper())
            result.append(cipher_alphabet[index])
        else:
            result.append(letter)
    return "".join(result)


def substitute_decrypt(message, cipher_alphabet):
    cipher_alphabet = cipher_alphabet.upper()
    if len(cipher_alphabet) != 26 or set(cipher_alphabet) != set(ALPHABET):
        raise ValueError("Cipher alphabet must be a permutation of A-Z")
    inverse = "".join(ALPHABET[cipher_alphabet.index(letter)] for letter in ALPHABET)
    return substitute(message, inverse)


def vigenere_encrypt(message, key):
    key = key.upper()
    if not key or any(letter not in ALPHABET for letter in key):
        raise ValueError("Key must contain only A-Z letters")
    result = []
    key_index = 0
    for letter in message:
        if letter in ALPHABET or letter in ALPHABET.lower():
            shift = ALPHABET.index(key[key_index % len(key)])
            result.append(caesar_encrypt(letter, shift))
            key_index += 1
        else:
            result.append(letter)
    return "".join(result)


def vigenere_decrypt(message, key):
    key = key.upper()
    if not key or any(letter not in ALPHABET for letter in key):
        raise ValueError("Key must contain only A-Z letters")
    inverse_key = "".join(ALPHABET[(-ALPHABET.index(letter)) % 26] for letter in key)
    return vigenere_encrypt(message, inverse_key)


if __name__ == "__main__":
    print("Caesar:", caesar_encrypt("HELLO", 3))
    assert caesar_encrypt("HELLO", 26) == "HELLO"
    assert caesar_decrypt("KHOOR", 3) == "HELLO"
    print("Substitution:", substitute("HELLO", SUBSTITUTION_ALPHABET))
    assert substitute_decrypt(substitute("HELLO", SUBSTITUTION_ALPHABET), SUBSTITUTION_ALPHABET) == "HELLO"
    print("Vigenere:", vigenere_encrypt("HELLO", "KEY"))
    assert vigenere_decrypt("RIJVS", "KEY") == "HELLO"
    assert vigenere_decrypt(vigenere_encrypt("HELLO, WORLD!", "KEY"), "KEY") == "HELLO, WORLD!"
