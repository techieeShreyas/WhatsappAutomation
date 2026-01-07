from cryptography.fernet import Fernet
9354201765
key = Fernet.generate_key()
cipher = Fernet(key)

#encryption
encrypted=cipher.encrypt(b"9369242751")
print("Encoded form:", encrypted.decode())

#decryption
decrypted = cipher.decrypt(encrypted)
print("Decoded form:", decrypted.decode())
