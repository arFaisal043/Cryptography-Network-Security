def encryption(plaintext, key):
    num_cols = len(key)
    num_rows = len(plaintext) // num_cols
    
    # Step 1: Build priority order for key digits manually
    # Key: "516290" -> Priorities: [4, 2, 5, 3, 6, 1] (1-based priority)
    priority = []
    for digit in key:
        count = 1
        for other_digit in key:
            if int(other_digit) < int(digit):
                count += 1
        priority.append(count)
        
    # Step 2: Fill grid row-by-row
    grid = []
    index = 0
    for r in range(num_rows):
        row = []
        for c in range(num_cols):
            row.append(plaintext[index])
            index += 1
        grid.append(row)
        
    # Step 3: Read columns in priority order (1 to num_cols)
    ciphertext = ""
    for target_prio in range(1, num_cols + 1):
        # Find which column index has this priority
        col_idx = 0
        for i in range(num_cols):
            if priority[i] == target_prio:
                col_idx = i
                break
        
        # Collect letters vertically down that column
        for r in range(num_rows):
            ciphertext += grid[r][col_idx]
            
    return ciphertext


def decryption(ciphertext, key):
    num_cols = len(key)
    num_rows = len(ciphertext) // num_cols
    
    # Step 1: Find priority order of key digits
    priority = []
    for digit in key:
        count = 1
        for other_digit in key:
            if int(other_digit) < int(digit):
                count += 1
        priority.append(count)
        
    # Step 2: Create an empty grid with dimensions (num_rows x num_cols)
    grid = []
    for r in range(num_rows):
        row = []
        for c in range(num_cols):
            row.append("")
        grid.append(row)
        
    # Step 3: Fill grid column-by-column in priority order
    cipher_idx = 0
    for target_prio in range(1, num_cols + 1):
        col_idx = 0
        for i in range(num_cols):
            if priority[i] == target_prio:
                col_idx = i
                break
        
        for r in range(num_rows):
            grid[r][col_idx] = ciphertext[cipher_idx]
            cipher_idx += 1
            
    # Step 4: Read plaintext row-by-row
    plaintext = ""
    for r in range(num_rows):
        for c in range(num_cols):
            plaintext += grid[r][c]
            
    return plaintext


# ________ Example:

p = "SOUTHEASTUNIVERSITYBANGLADESHZ"
k = "516290"

encrypted = encryption(p, k)
print("ENCRYPTION:", encrypted)

decrypted = decryption(encrypted, k)
print("DECRYPTION:", decrypted)