# -*- coding: utf-8 -*-
import random
import time
character = 0 
bob_recieved_bits = ""
one_time_pad = ""

#converts user input into binary
def text_to_binary(text):
    binarysword = ''.join(format(ord(char), '08b') for char in text)
    return binarysword
sword = input("Enter your secret message:\n")
time.sleep(0.5)
#store the result of the binary conversion function
binary_result = text_to_binary(sword)
print(f"Your message is converted to binary: {binary_result}")
time.sleep(1.5)
#generate random bits for alice, 4x the secret word's bit count
alice_bits = ''.join(random.choice(['0', '1']) for i in range(len(binary_result)*4))
print("Alice randomly generates bits:")
time.sleep(1.5)
print(alice_bits)
time.sleep(2)
#generate random bases for alice
alice_bases = ''.join(random.choice(['+', 'x'])for char in alice_bits)
print("Alice randomly generates bases:")
time.sleep(1.5)
print(alice_bases)
time.sleep(2)
#generate random bases for bob
bob_bases = ''.join(random.choice(['+', 'x'])for char in alice_bits)
print("Bob randomly generates bases:")
time.sleep(1.5)
print(bob_bases)
time.sleep(2)

#retain the bits that were sent on the same basis, replace the ones that were not with a random bit to simulate real qkd
#the information that bob recieved is displayed
for i in range(len(alice_bits)):
    if alice_bases[i] != bob_bases[i]:
        bob_recieved_bits += random.choice(['0', '1'])
time.sleep(1.5)
print(bob_recieved_bits)
time.sleep(2)
#alice and bob compare their bases used, all bits measured in different bases are dropped
#a one time pad is created
for i in range(len(bob_recieved_bits)):
    if alice_bases[i] == bob_bases[i]:
        one_time_pad += bob_recieved_bits[i]
print("Bob drops bits measured in the wrong basis:")
time.sleep(1.5)
print(one_time_pad)
time.sleep(2)
#the binary format of the secret phrase is encrypted by adding the one time pad to it
encrypted_word = ''.join(str(int(binary_result[i]) ^ int(one_time_pad[i])) for i in range (len(binary_result)))
print("Alice encrypts the message:")
time.sleep(1.5)
print(encrypted_word)
time.sleep(2)
#the encrypted phrase is decrypted by adding the one time pad again
decrypted_word = ''.join(str(int(encrypted_word[i]) ^ int(one_time_pad[i])) for i in range (len(encrypted_word)))
print("Bob decrypts the message:")
time.sleep(1.5)
print(decrypted_word)
time.sleep(2)
#the decrypted phrase is converted from binary back into letters
word_output = ''.join(chr(int(decrypted_word[i:i+8], 2)) for i in range(0, len(decrypted_word), 8))
print(f"Bob recieved the message: {word_output}")
    else:
        bob_recieved_bits += alice_bits[i]
print("Bob recieves the bits:")
input("")


