alphabet = "ABCDEFGHIKLMNOPQRSTUVWXYZ"

def prepare_key_matrix(key):
    # 1. Clean key: uppercase, replace J with I, remove duplicates
    clean_key = ""
    for char in key.upper():
        if char == "J":
            char = "I"
        if char >= "A" and char <= "Z":
            if char not in clean_key:
                clean_key += char

    # 2. Add remaining alphabet letters
    for char in alphabet:
        if char not in clean_key:
            clean_key += char

    # 3. Create 5x5 matrix
    matrix = []
    for r in range(5):
        row = []
        for c in range(5):
            row.append(clean_key[r * 5 + c])
        matrix.append(row)

    return matrix


def prepare_plaintext(text):
    # 1. Clean spaces and replace J with I
    clean_text = ""
    for char in text.upper():
        if char == "J":
            clean_text += "I"
        elif char >= "A" and char <= "Z":
            clean_text += char

    # 2. Separate duplicate letters with X (or Z if letter is X)
    prepared = ""
    i = 0
    while i < len(clean_text):
        char1 = clean_text[i]
        prepared += char1

        if i + 1 < len(clean_text):
            char2 = clean_text[i + 1]
            if char1 == char2:
                filler = "Z" if char1 == "X" else "X"
                prepared += filler
                i += 1
            else:
                prepared += char2
                i += 2
        else:
            i += 1

    # 3. If odd length, append X (or Z if last letter is X)
    if len(prepared) % 2 != 0:
        prepared += "Z" if prepared[-1] == "X" else "X"

    return prepared


def find_position(matrix, char):
    for r in range(5):
        for c in range(5):
            if matrix[r][c] == char:
                return r, c


def playfair_encrypt(plaintext, key):
    matrix = prepare_key_matrix(key)
    prepared_text = prepare_plaintext(plaintext)
    ciphertext = ""

    for i in range(0, len(prepared_text), 2):
        r1, c1 = find_position(matrix, prepared_text[i])
        r2, c2 = find_position(matrix, prepared_text[i + 1])

        # Same Row: shift right (+1)
        if r1 == r2:
            ciphertext += matrix[r1][(c1 + 1) % 5]
            ciphertext += matrix[r2][(c2 + 1) % 5]
        # Same Column: shift down (+1)
        elif c1 == c2:
            ciphertext += matrix[(r1 + 1) % 5][c1]
            ciphertext += matrix[(r2 + 1) % 5][c2]
        # Rectangle Rule: swap columns
        else:
            ciphertext += matrix[r1][c2]
            ciphertext += matrix[r2][c1]

    return ciphertext


def playfair_decrypt(ciphertext, key):
    matrix = prepare_key_matrix(key)
    plaintext = ""

    for i in range(0, len(ciphertext), 2):
        r1, c1 = find_position(matrix, ciphertext[i])
        r2, c2 = find_position(matrix, ciphertext[i + 1])

        # Same Row: shift left (-1)
        if r1 == r2:
            plaintext += matrix[r1][(c1 - 1) % 5]
            plaintext += matrix[r2][(c2 - 1) % 5]
        # Same Column: shift up (-1)
        elif c1 == c2:
            plaintext += matrix[(r1 - 1) % 5][c1]
            plaintext += matrix[(r2 - 1) % 5][c2]
        # Rectangle Rule: swap columns
        else:
            plaintext += matrix[r1][c2]
            plaintext += matrix[r2][c1]

    return plaintext


# --- Testing with Example from Image 3 ---
p = "BASS MEANING THE FISH"
k = "DIGITAL REFERRING"

encrypted = playfair_encrypt(p, k)
print("ENCRYPTION:", encrypted)

decrypted = playfair_decrypt(encrypted, k)
print("DECRYPTION:", decrypted)