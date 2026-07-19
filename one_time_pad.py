alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def otp_encrypt(plain_text, secret_key):
    cipher_text = ""

    for i in range(len(plain_text)):
        p_char = plain_text[i]
        k_char = secret_key[i]
        
        p_index = alphabet.index(p_char) + 1
        k_index = alphabet.index(k_char) + 1
        
        c_index = p_index + k_index
        c_index_wrapped = ((c_index - 1) % 26) + 1
        
        cipher_text += alphabet[c_index_wrapped - 1]
        
    return cipher_text


def otp_decrypt(cipher_text, secret_key):
    plain_text = ""
    
    for i in range(len(cipher_text)):
        c_char = cipher_text[i]
        k_char = secret_key[i]
        
        c_index = alphabet.index(c_char) + 1
        k_index = alphabet.index(k_char) + 1
        
        p_index = c_index - k_index
        p_index_wrapped = ((p_index - 1) % 26) + 1
        
        plain_text += alphabet[p_index_wrapped - 1]
        
    return plain_text


p = "APPLE"
key = "ELEPHANT"  

encryption = otp_encrypt(p, key)
print("ENCRYPTION:", encryption)  

decryption = otp_decrypt(encryption, key)
print("DECRYPTION:", decryption)  