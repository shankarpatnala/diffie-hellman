# Diffie-Hellman Key Exchange Algorithm

def diffie_hellman():
    # Step 1: Publicly known values
    P = 23   # Prime number
    G = 9    # Primitive root modulo P

    print("Publicly shared variables:")
    print(f"P (prime): {P}")
    print(f"G (base): {G}")

    # Step 2: Private keys (chosen secretly by Alice and Bob)
    a = 4  # Alice's private key
    b = 3  # Bob's private key

    print("\nPrivate keys:")
    print(f"Alice's private key (a): {a}")
    print(f"Bob's private key (b): {b}")

    # Step 3: Compute public keys
    x = pow(G, a, P)  # Alice's public key
    y = pow(G, b, P)  # Bob's public key

    print("\nPublic keys:")
    print(f"Alice's public key (x): {x}")
    print(f"Bob's public key (y): {y}")

    # Step 4: Exchange and compute shared secret
    ka = pow(y, a, P)  # Alice computes shared key
    kb = pow(x, b, P)  # Bob computes shared key

    print("\nShared secret computation:")
    print(f"Alice's computed key: {ka}")
    print(f"Bob's computed key: {kb}")

    if ka == kb:
        print("\n Key exchange successful! Shared secret key =", ka)
    else:
        print("\n Key exchange failed!")

# Run the algorithm
diffie_hellman()
