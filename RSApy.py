# Python Program for implementation of RSA Algorithm
# time complexity O(log n)
def power(base, expo, m):
    res = 1
    base = base % m
    while expo > 0:
        if expo & 1:
            res = (res * base) % m
        base = (base * base) % m
        expo = expo // 2
    return res

# Function to find modular inverse of e modulo phi(n)
# Here we are calculating phi(n) using Hit and Trial Method
# but we can optimize it using Extended Euclidean Algorithm
def modInverse(e, phi):
    
    # for d in range(2, phi):
    #     if (e * d) % phi == 1:
    #         return d
    # return -1
    
    # For easy understanding, using Hit and Trial Method 
    # Time complexity O(n)
    for k in range(2, phi):

        d = (1 + (k * phi)) // e
        if (e * d) % phi == 1:
            return d

# RSA Key Generation
def generateKeys():
    p = 233
    q = 401
    
    n = p * q
    phi = (p - 1) * (q - 1)

    # Choose e, where 1 < e < phi(n) and gcd(e, phi(n)) == 1
    e = 0
    for e in range(2, phi):
        if gcd(e, phi) == 1:
            
            print(f"Chosen e: {e}")
            break

    # Compute d such that e * d ≡ 1 (mod phi(n))
    d = modInverse(e, phi)

    return e, d, n

# Function to calculate gcd
def gcd(a, b):
    
    # while b != 0 :
    #     a, b = b, a % b
    # return a

    while b != 0 :
        temp = a % b
        a = b
        b = temp 
        
    return a   

# Encrypt message using public key (e, n)
def encrypt(m, e, n):
    return power(m, e, n)

# Decrypt message using private key (d, n)
def decrypt(c, d, n):
    return power(c, d, n)

# Main execution
if __name__ == "__main__":
    
    # Key Generation
    e, d, n = generateKeys()
  
    print(f"Public Key (e, n): ({e}, {n})")
    print(f"Private Key (d, n): ({d}, {n})")

    # Message
    M = 81904  # Example message
    print(f"Original Message: {M}")

    # Encrypt the message
    C = encrypt(M, e, n)
    print(f"Encrypted Message: {C}")

    # Decrypt the message
    decrypted = decrypt(C, d, n)
    print(f"Decrypted Message: {decrypted}")
    