Python simulation of BB84 quantum key distribution (QKD) that I wrote for the Quantum Research and Applications Branch of Naval Air Systems Command. The user types a message, and Alice sends random bits in random bases, four for every bit of the message. She and Bob keep only the bits where their bases match (about half), and use them as a one-time pad to encrypt the message with XOR.

In the eavesdropper version, Eve measures every bit and resends it. She guesses the wrong basis half the time, which causes errors in about 25% of the key. These errors and detected by Alice and Bob and they stop transmission.

I also wrote the Arduino code for a physical version, which uses motorized rotation stages to set the polarization and photoresistors to read incoming bits.
