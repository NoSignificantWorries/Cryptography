
p = 13
g = 11

a = 6
b = 15

A = pow(g, a, p)
B = pow(g, b, p)

key_alice = pow(B, a, p)
key_bob = pow(A, b, p)

print("A:", A)
print("B:", B)

print("secret a:", key_alice)
print("secret b:", key_bob)

if key_alice == key_bob:
    print("Ok")
else:
    print("Err")


