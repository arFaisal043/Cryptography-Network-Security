alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# APPLE

def caesar_encrypt(plain_text, key):
    cipher_text = ""

    for char in plain_text:
        if char in alphabet:
            current_position = alphabet.index(char)  # current position(p) --> (0 to 25)
            new_position = (current_position + key) % 26  # Add the key and mod by % 26
            cipher_text += alphabet[new_position]  # encrypted letter
        else:
            cipher_text += char
    return cipher_text

def caesar_decrypt(cipher_text, key):
    plain_text = ""

    for char in cipher_text:
        if char in alphabet:
            current_position = alphabet.index(char)
            new_position = (current_position - key) % 26 
            plain_text += alphabet[new_position]
        else:
            plain_text += char
    return plain_text



# _______ Test Case 1___________________________
p = "APPLE"
k = 5
caesar_encrypt = caesar_encrypt(p, k)
caesar_decrypt = caesar_decrypt(caesar_encrypt, k)

print(f"Encryption: ", caesar_encrypt)
print(f"Decryption: ", caesar_decrypt)


# _______ Test Case 2___________________________
# p = "APPLE"
# k = 3536
# caesar_encrypt = caesar_encrypt(p, k)
# caesar_decrypt = caesar_decrypt(caesar_encrypt, k)
# print(f"Encryption: ", caesar_encrypt)
# print(f"Decryption: ", caesar_decrypt)