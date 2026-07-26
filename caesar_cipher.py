alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def caesar_encrypt(plain_text, key):
    cipher_text = ""

    for char in plain_text:
        if char in alphabet:
            current_position = alphabet.index(char) + 1
            raw_position = current_position + key
            new_position = ((raw_position - 1) % 26) + 1

            cipher_text += alphabet[new_position - 1]
        else:
            cipher_text += char
            
    return cipher_text

def caesar_decrypt(cipher_text, key):
    plain_text = ""

    for char in cipher_text:
        if char in alphabet:
            current_position = alphabet.index(char) + 1
            raw_position = current_position - key
            new_position = ((raw_position - 1) % 26) + 1

            plain_text += alphabet[new_position - 1]
        else:
            plain_text += char
            
    return plain_text


# _______ Test Case 1  ___________________________
p = "APPLE"
# k = 5

# encrypted_result = caesar_encrypt(p, k)
# decrypted_result = caesar_decrypt(encrypted_result, k)

# print("Encryption: ", encrypted_result)  
# print("Decryption: ", decrypted_result)   


# _______ Test Case 2  ___________________________
k2 = 3536

encrypted_result_2 = caesar_encrypt(p, k2)
decrypted_result_2 = caesar_decrypt(encrypted_result_2, k2)

print("Encryption 2: ", encrypted_result_2)  
print("Decryption 2: ", decrypted_result_2)  