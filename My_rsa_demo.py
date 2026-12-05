import rsa
public_key, private_key= rsa.newkeys(512)
message="Hello people i'm alive".encode()#we write a message and turn it into bits/this is required for enryption
#lock the message using the public key
encrypted_message= rsa.encrypt(message, public_key)
#unlock the message using the private key
decrypted_message= rsa.decrypt(encrypted_message, private_key)
#show the decrypted message to show that it worked
print("The decrypted message is:", decrypted_message.decode())