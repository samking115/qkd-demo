# -*- coding: utf-8 -*-
import sys
sys.path.append('C:/Users/intern/Desktop/QKD Demo Alice')
import serial
import time
import random
import msvcrt
import os

#modify this value on BOTH alice and bob's code to change the number of bits being sent
data = 15


#arduino stuff
arduino_port = 'COM4'
baud_rate = 9600
ard = serial.Serial('COM4', 9600)

#rotary motor stuff
sera = serial.Serial('COM5', baudrate=9600, timeout=2)

#set velocity
sera.write(b'0sv32\r\n')
time.sleep(0.1)


#set jog distance
sera.write(b'0sj000002000\r\n')
time.sleep(0.1)


#go home
sera.write(b'0ma00000000\r\n') #move to 0 deg polarization

def negfortyfive(ser):
    ser.write(b'0ma00002000\r\n') #move to -45 deg polarization
    time.sleep(1)
    
def zero(ser):
    ser.write(b'0ma00000000\r\n') #move to 0 deg polarization
    time.sleep(1)
    



def fortyfive(ser):
    ser.write(b'0ma00000000\r\n') #move to 0 deg polarization
    time.sleep(0.5)
    ser.write(b'0mrFFFFE000r\n') #move relative to +45 degree polarization
    time.sleep(0.5)

def ninety(ser):
    ser.write(b'0ma00000000\r\n') #move to 0 deg polarization
    time.sleep(0.5)
    ser.write(b'0mrFFFFC000\r\n') #move relative to +90 degree polarization
    time.sleep(0.5)

def flash():
    ard.write(b'flash\n')

#converts user input into binary
#sword = input("Enter your secret message:\n")







#binary_result = ''.join(format(ord(char), '08b') for char in sword)
#print(f"Binary representation of your secret word: {binary_result}")
print("Alice (Transmiter)".center(os.get_terminal_size().columns))
#generate random bits for alice, 4x the secret word's bit count
alice_bits = ''.join(random.choice(['0', '1']) for i in range(data)) #43


#generate random bases for alice
alice_bases = ''.join(random.choice(['+', 'x'])for char in alice_bits)
print(f"Bases:{'|'.join(alice_bases)}")
print(f"Bits :{'|'.join(alice_bits)}")



input("Press enter to begin transmitting")
ard.write(b'start\n')
#moves alice into correct position for each basis/bit
for i in range(len(alice_bits)):
    if alice_bases[i] == "+":
        if alice_bits[i] == "0":
            zero(sera)
        else:
            ninety(sera)

    else:
        if alice_bits[i] == "0":
            negfortyfive(sera)
        else:
            fortyfive(sera)

    if msvcrt.kbhit():
        key1 = msvcrt.getch()
        if key1 == b'q':
            ard.close()
            sera.close()
            sys.exit
    highlight = i
    os.system('cls')
    print("Alice (Transmiter)".center(os.get_terminal_size().columns))
    print("Bases:", end="")
    for ch, item in enumerate(alice_bases):
        if ch == highlight:
            print(f"\033[42;30m{item}\033[0m", end="|")
        else:
            print(item, end="|")
    print()

    print("Bits :", end="")
    for ch, item in enumerate(alice_bits):
        if ch == highlight:
            print(f"\033[42;30m{item}\033[0m", end="|")
        else:
            print(item, end="|")
    print()
    
    print(f"Sending a {alice_bits[i]} on the {alice_bases[i]} basis...")
    
    
    
    flash()
    time.sleep(2)

os.system('cls')
print("Alice (Transmiter)".center(os.get_terminal_size().columns))
print("Comparing Bases...")
time.sleep(1.5)
ard.write((f'{alice_bases}\n').encode())
time.sleep(3)
last_line = None
while ard.in_waiting > 0:
    msg = ard.readline().decode().strip()

print("Alice Bases:", end="")
for i in range (len(alice_bases)):
    if msg[i] == alice_bases[i]:
        print(alice_bases[i], end="|")
    else:
        print(f"\033[41m{alice_bases[i]}\033[0m", end="|")
print()

print("Bob Bases  :", end="")
for i in range (len(alice_bases)):
    if msg[i] == alice_bases[i]:
        print(msg[i], end="|")
    else:
        print(f"\033[41m{msg[i]}\033[0m", end="|")
print()
otp = []
print("Bits       :", end="")
for i in range(len(alice_bits)):
    if msg[i] == alice_bases[i]:
        print(alice_bits[i], end="|")
    else:
        print(f"\033[41m{alice_bits[i]}\033[0m", end="|")
print()
for i in range(len(alice_bases)):
    if alice_bases[i] == msg[i]:
        otp.append(alice_bits[i])
print("One Time Pad:", *otp)
input("Enter to exit")



#set absolute position
#ser.write(b'0ma000000000')

#stop motor
#ser.write(b'0st\r\n')
ard.close()
sera.close()

