# -*- coding: utf-8 -*-
import random
import time
character = 0 
bob_recieved_bits = ""
eve_recieved_bits = ""
a_one_time_pad = ""
b_one_time_pad = ""
 
#converts user input into binary
def text_to_binary(text):
    binarysword = ''.join(format(ord(char), '08b') for char in text)
    return binarysword
sword = input("Enter your secret message:\n")
time.sleep(2)
#store the result of the binary conversion function
binary_result = text_to_binary(sword)
print(f"Binary representation of your secret word: {binary_result}")
time.sleep(2)
#generate random bits for alice, 4x the secret word's bit count
alice_bits = ''.join(random.choice(['0', '1']) for i in range(len(binary_result)*4))
print(f"Alice randomly generated bits: {alice_bits}")
time.sleep(2)
#generate random bases for alice
alice_bases = ''.join(random.choice(['+', 'x'])for char in alice_bits)
print(f"Alice randomly generated bases: {alice_bases}")
time.sleep(2)
#generate random bases for eve
eve_bases = ''.join(random.choice(['+', 'x'])for char in alice_bits)
print(f"Eve randomly generated bases: {eve_bases}")
time.sleep(2)
#eve recieves the bits using her chosen bases. if they match the correct bit is recieved, otherwise a random bit is chosen
for i in range(len(alice_bits)):
    if alice_bases[i] != eve_bases[i]:
        eve_recieved_bits += random.choice(['0', '1'])
    else:
        eve_recieved_bits += alice_bits[i]
print(f"Eve recieved bits: {eve_recieved_bits}")

time.sleep(2)
#generate random bases for bob
bob_bases = ''.join(random.choice(['+', 'x'])for char in alice_bits)
print(f"Bob randomly generated bases: {bob_bases}")
time.sleep(2)

#bob recieves the bits from eve, if they match then the correct bit is recieved
for i in range(len(eve_recieved_bits)):
    if eve_bases [i] != bob_bases[i]:
        bob_recieved_bits += random.choice(['0', '1'])
    else:
        bob_recieved_bits += eve_recieved_bits[i]
print(f"Bob recieved bits: {bob_recieved_bits}")
time.sleep(2)
#any bits that had a difference in bases between alice and bob are dropped by alice
for i in range(len(alice_bits)):
    if alice_bases[i] == bob_bases[i]:
        a_one_time_pad += alice_bits[i]
print(f"Alice's one time pad: {a_one_time_pad}")

time.sleep(2)
#any bits that had a difference in bases between alice and bob are dropped by bob
for i in range(len(bob_recieved_bits)):
    if alice_bases[i] == bob_bases[i]:
        b_one_time_pad += bob_recieved_bits[i]
print(f"Bob's one time pad: {b_one_time_pad}")

time.sleep(2)
#the binary format of the secret message is encrypted by adding the one time pad to it
encrypted_word = ''.join(str(int(binary_result[i]) ^ int(a_one_time_pad[i])) for i in range (len(binary_result)))
print(f"Encrypted word in binary: {encrypted_word}")
time.sleep(2)
#the encrypted message is decrypted by adding the one time pad again
decrypted_word = ''.join(str(int(encrypted_word[i]) ^ int(b_one_time_pad[i])) for i in range (len(encrypted_word)))
print(f"Decrypted word in binary: {decrypted_word}")
time.sleep(2)
#the decrypted message is converted from binary back into letters
word_output = ''.join(chr(int(decrypted_word[i:i+8], 2)) for i in range(0, len(decrypted_word), 8))
print(f"Bob recieved the message: {word_output}")
time.sleep(2)
#the one time pads that alice and bob have are compared, the error rate is determined
errors = sum(1 for a, b in zip(a_one_time_pad, b_one_time_pad) if a != b)
percentage = (errors / len(a_one_time_pad))*100
if percentage >= 20:
    print(f"Error percetage: {percentage} EVE DETECTED")
else:
    print(f"Error percetage: {percentage} EVE NOT DETECTED")
input()
