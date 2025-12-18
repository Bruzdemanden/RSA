import math 
import random 

def is_prime(number):
    if number < 2:
        return False
    
    limit = int(math.sqrt(number))
    for i in range(2,limit + 1):
        if number % i == 0:
            return False
    return True

def generate_prime(min_value, max_value):
    prime = random.randint(min_value, max_value)
    
    while not is_prime(prime):
        prime = random.randint(min_value, max_value)
    
    return prime

def mod_inverse(e, phi): #Extended Euclidean Algorithm
    t, new_t = 0, 1
    r, new_r = phi, e

    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r

    if r != 1:
        raise ValueError("Inverse mod does not exist")

    return t % phi

    
    #for d in range(3, phi):
        #if (e*d) % phi == 1 :
            #return d
        #else:
            #raise ValueError("mod_inverse does not exist")
            


#n=n*q
p = generate_prime(10000,75000)
q = generate_prime(10000,75000)

while p==q:
    q = generate_prime(10000,75000)

n = p*q
phi_n = (p-1)*(q-1)


#publickey e
e = random.randint(3, phi_n)
while math.gcd(e, phi_n) != 1:
     e = random.randint(3, phi_n)

#private key
d = mod_inverse(e, phi_n)

    
message = input("Enter your message to Encrypt: ")


print("Prime number p:", p)
print("Prime number q:", q)
print("Public key:", e)
print("Private key:", d)
print("n:", n)
print("Phi of n:", phi_n, "(Secret)")
print(message, "is your chosen message.")

#Encryption
message_encoded = [ord(ch) for ch in message] #using ord to convert char to int with UNICODE

print("Message encoded with UNICODE:", message_encoded)

ciphertext = [pow(ch, e, n) for ch in message_encoded]

print(message, "Ciphered to:", ciphertext)

#Decryption
Decode_msg = [pow(ch, d, n) for ch in ciphertext]
msg = "".join(chr(ch) for ch in Decode_msg)
print("The original message is:", msg)