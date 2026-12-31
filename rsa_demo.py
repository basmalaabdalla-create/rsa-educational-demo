from math import gcd 

#two small prime numbers 
p = 61
q = 53

n = (p*q)
T = (p-1)*(q-1)

#choose public exponent such that e is less than Totient , prime and is not a factor of the Totient  
e = 17 
while gcd(e,T)!= 1: #meaning T and e share Factors 
    e += 2 

d = pow(e, -1, T)

#Create Tuple(unchangeable list) for the keys
public_key = (e , n)
private_key = (d , n)

print(f"Public Key (e, n): {public_key}")
print(f"Private Key (d, n): {private_key}\n")

#Start Encryption (cipher text = message^e MOD n)
def encrypt(message:str, pub_key: tuple) -> list:
    e, n = pub_key
    # Convert each letter to its ASCII integer then encrypt it
    return[pow(ord(char), e, n) for char in message]


#Decryption (message = cipher text^d MOD n)
def decrypt(ciphertext: list, priv_key: tuple) -> str:
    d, n = priv_key
    # Decrypt each integer then convert it to its ASCII charachter 
    return "".join([chr(pow(char, d, n)) for char in ciphertext])


#---------------------IMPLEMENTING-----------------------#
secret_message = input("Enter secret message to encrypt: ")
print(f"original message: {secret_message}")

encrypted_message = encrypt(secret_message, public_key)
print(f"Encrypted message: {encrypted_message}")

decrypted_message = decrypt(encrypted_message, private_key)
print(f"Decrypted message: {decrypted_message}")
