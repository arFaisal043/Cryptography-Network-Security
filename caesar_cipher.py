alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def caesar_encrypt(plain_text, key):
    cipher_text = ""

    for char in plain_text:
        if char in alphabet:
            # 1. Get 1-based position (A=1, B=2, ..., Z=26)
            current_position = alphabet.index(char) + 1
            
            # 2. Add key
            raw_position = current_position + key
            
            # 3. Handle 1-based wrap-around with % 26
            new_position = ((raw_position - 1) % 26) + 1
            
            # 4. Grab letter using 0-based lookup index (new_position - 1)
            cipher_text += alphabet[new_position - 1]
        else:
            cipher_text += char
            
    return cipher_text

def caesar_decrypt(cipher_text, key):
    plain_text = ""

    for char in cipher_text:
        if char in alphabet:
            # 1. Get 1-based position (A=1, B=2, ..., Z=26)
            current_position = alphabet.index(char) + 1
            
            # 2. Subtract key
            raw_position = current_position - key
            
            # 3. Handle 1-based wrap-around with % 26
            new_position = ((raw_position - 1) % 26) + 1
            
            # 4. Grab letter using 0-based lookup index (new_position - 1)
            plain_text += alphabet[new_position - 1]
        else:
            plain_text += char
            
    return plain_text


# _______ Test Case 1 (K = 5) ___________________________
p = "APPLE"
k = 5

encrypted_result = caesar_encrypt(p, k)
decrypted_result = caesar_decrypt(encrypted_result, k)

print("--- Test Case 1 (K = 5) ---")
print("Encryption: ", encrypted_result)   # Output: FUUQJ
print("Decryption: ", decrypted_result)   # Output: APPLE


# _______ Test Case 2 (K = 3536) ___________________________
k2 = 3536

encrypted_result_2 = caesar_encrypt(p, k2)
decrypted_result_2 = caesar_decrypt(encrypted_result_2, k2)

print("\n--- Test Case 2 (K = 3536) ---")
print("Encryption 2: ", encrypted_result_2)  # Output: APPLE
print("Decryption 2: ", decrypted_result_2)  # Output: APPLE