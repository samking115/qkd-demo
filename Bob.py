# -*- coding: utf-8 -*-
import sys
sys.path.append('C:/Users/amber.manspeaker/Desktop/Sam')
import serial
import time
import random
import msvcrt
import os

#modify this variable on BOTH alice and bob's code to change the number of bits being sent
data = 15

#if troubleshooting, modify this value until Bob records bits correctly, generally between 120 and 180
threshold = 120

baud_rate = 9600
#rotary motor stuff
serb = serial.Serial('COM7', baudrate=9600, timeout=2)
ard = serial.Serial('COM8', baudrate=9600, timeout=1)
time.sleep(2)
ard.reset_input_buffer()
recieved_bits = []
global cur_bit
cur_bit = 9
#set velocity
serb.write(b'0sv32\r\n')
time.sleep(0.1)

#set jog distance
serb.write(b'0sj000002000\r\n')
time.sleep(0.1)

#go home
serb.write(b'0ma00000000\r\n') #move to 0 deg polarization

def zero(ser):
    ser.write(b'0ma00000000\r\n') #move to 0 deg polarization
    time.sleep(1)
    
def fortyfive(ser):
    ser.write(b'0ma00000000\r\n') #move to 0 deg polarization
    time.sleep(0.5)
    ser.write(b'0mrFFFFE000r\n') #move relative to +45 degree polarization
    time.sleep(0.5)

def checklight():
    global cur_bit
    ard.write(b'R')
    line = ard.readline().decode('utf-8').strip()
    light1, light2 = [int(x) for x in line.split(',')]
    if light1 >= threshold:
        cur_bit = 1
    elif light2 >= threshold:
        cur_bit = 0

print("Bob (Reciever)".center(os.get_terminal_size().columns))


#generate random bases for bob
bob_bases = ''.join(random.choice(['+', 'x'])for i in range(data)) #42
print(f"Bases: {'|'.join(bob_bases)}")

while True:
    if ard.in_waiting > 0:
        l = ard.readline().decode().strip()
        if l == "start":
            break
for i in bob_bases:
    recieved_bits.append(" ")
print(f"Bits : {'|'.join(recieved_bits)}")


#moves bob into correct position for each basis
for i in range(len(bob_bases)):
    if bob_bases[i] == "+":
        zero(serb)
    else:
        fortyfive(serb)
   # go = input("READY")
    if msvcrt.kbhit():
       key1 = msvcrt.getch()
       if key1 == b'q':
           serb.close()
           ard.close()
           sys.exit
    highlight = i
    os.system('cls')
    print("Bob (Reciever)".center(os.get_terminal_size().columns))
    print("Bases:", end="")
    for ch, item in enumerate(bob_bases):
        if ch == highlight:
            print(f"\033[42;30m{item}\033[0m", end="|")
        else:
            print(item, end="|")
    print()
    print("Bits :", end="")
    for ch, item in enumerate(recieved_bits):
        if ch == highlight:
            print(f"\033[42;30m{item}\033[0m", end="|")
        else:
            print(item, end="|")
    print()
    print(f"Recieving on the {bob_bases[i]} basis")
    end = time.time()+2
    while time.time() < end:
        checklight()
    if cur_bit == 0 or cur_bit == 1:
        recieved_bits[i] = cur_bit
        cur_bit = 9
    else:
        print("Error while recieving bit")

os.system('cls')
print("Bob (Reciever)".center(os.get_terminal_size().columns))
print("Comparing Bases...")
time.sleep(2)
last_line = None
while ard.in_waiting > 0:
    msg = ard.readline().decode().strip()
os.system('cls')
ard.write((f'{bob_bases}\n').encode())
print("Bob (Reciever)".center(os.get_terminal_size().columns))
#time.sleep(2)
print("Bob Bases  :", end="")
for i in range(len(bob_bases)):
    if bob_bases[i] == msg[i]:
        print(bob_bases[i], end="|")
    else:
        print(f"\033[41m{bob_bases[i]}\033[0m", end="|")
print()

print("Alice Bases:", end="")
for i in range(len(bob_bases)):
    if msg[i] == bob_bases[i]:
        print(msg[i], end="|")
    else:
        print(f"\033[41m{msg[i]}\033[0m", end="|")
print()
    
print("Bits       :", end="")
for i in range(len(recieved_bits)):
    if bob_bases[i] == msg[i]:
        print(recieved_bits[i], end="|")
    else:
        print(f"\033[41m{recieved_bits[i]}\033[0m", end="|")
print()
otp = []

for i in range(len(bob_bases)):
    if bob_bases[i] == msg[i]:
        otp.append(recieved_bits[i])
print("One Time Pad:", *otp)#''.join(str(otp) for bit in otp))
#print("Bob (Reciever)".center(os.get_terminal_size().columns))
#print(f"Bases: {'|'.join(bob_bases)}")
#print(f"Bits : {'|'.join(recieved_bits)}")
#print("Press enter to exit")
input("Enter to exit")




#set absolute position
#ser.write(b'0ma000000000')

#stop motor
#ser.write(b'0st\r\n')

serb.close()
ard.close()