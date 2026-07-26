alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def get_mod_inverse(a, m):
    # Find modular multiplicative inverse (a * x) % m == 1
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    return 1


def get_decryption_key(key_matrix):
    a = key_matrix[0][0]
    b = key_matrix[0][1]
    c = key_matrix[1][0]
    d = key_matrix[1][1]

    # 1. Determinant = (a*d) - (b*c)
    det = (a * d) - (b * c)
    det_mod = det % 26

    # 2. Inverse of matrix: [[d, -b], [-c, a]]
    inv_matrix = [
        [d, (-b) % 26],
        [(-c) % 26, a]
    ]

    # 3. Find modular inverse of determinant
    det_inv = get_mod_inverse(det_mod, 26)

    # 4. Decryption Key = (det_inv * inv_matrix) % 26
    dec_key = [
        [(det_inv * inv_matrix[0][0]) % 26, (det_inv * inv_matrix[0][1]) % 26],
        [(det_inv * inv_matrix[1][0]) % 26, (det_inv * inv_matrix[1][1]) % 26]
    ]

    return dec_key


def hill_encrypt(plaintext, key_matrix):
    ciphertext = ""
    # Process text in pairs (block size = 2)
    for i in range(0, len(plaintext), 2):
        p1 = alphabet.index(plaintext[i])
        p2 = alphabet.index(plaintext[i + 1])

        # Matrix multiplication: [K] * [P]
        c1 = (key_matrix[0][0] * p1 + key_matrix[0][1] * p2) % 26
        c2 = (key_matrix[1][0] * p1 + key_matrix[1][1] * p2) % 26

        ciphertext += alphabet[c1] + alphabet[c2]

    return ciphertext


def hill_decrypt(ciphertext, key_matrix):
    dec_key = get_decryption_key(key_matrix)
    plaintext = ""

    # Process ciphertext in pairs (block size = 2)
    for i in range(0, len(ciphertext), 2):
        c1 = alphabet.index(ciphertext[i])
        c2 = alphabet.index(ciphertext[i + 1])

        # Matrix multiplication: [K_D] * [C]
        p1 = (dec_key[0][0] * c1 + dec_key[0][1] * c2) % 26
        p2 = (dec_key[1][0] * c1 + dec_key[1][1] * c2) % 26

        plaintext += alphabet[p1] + alphabet[p2]

    return plaintext


# --- Testing with Example from Image 1, 2 & 3 ---
plaintext = "SAMI"
key_matrix = [
    [3, 1],
    [6, 5]
]

encrypted = hill_encrypt(plaintext, key_matrix)
print("ENCRYPTION:", encrypted)  # Output: CESI

decrypted = hill_decrypt(encrypted, key_matrix)
print("DECRYPTION:", decrypted)  # Output: SAMI