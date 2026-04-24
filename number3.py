import hashlib
import time

def solve_part3():
    target_c = "b20f8b0405b88e2b0b50eb3356d34ba7"
    print("Running Attack #3: Brute-force with Salt and 3x KDF...")

    start_time = time.time()

    for s in range(10):
        salt = str(s)
        print(f"[*] Crunching 3x KDF for Salt '{salt}'...")
        
        for i in range(1000000):
            pin = f"{i:06d}"
            
            # Step A: h0 = salt || PIN
            h0 = salt + pin 
            
            # Step B, C, D: Hash it 3 times sequentially
            h1 = hashlib.md5(h0.encode()).hexdigest()
            h2 = hashlib.md5(h1.encode()).hexdigest()
            h3 = hashlib.md5(h2.encode()).hexdigest()
            
            if h3 == target_c:
                end_time = time.time()
                print(f"\n Success! Target C -> Salt: {salt} | PIN: {pin}")
                print(f" Time taken: {round(end_time - start_time, 2)} seconds")
                return

    print("\n Attack finished. Hash not found.")

solve_part3()