import hashlib
import time

def solve_part2():
    target_b = "8d4c531eb4b0f54df72aa6839abbeaec"
    print("Running Attack #2: Brute-force with Salt...")
    
    start_time = time.time()

    for s in range(10):
        salt = str(s)
        print(f"[*] Checking all 1,000,000 PINs for Salt '{salt}'...")
        
        for i in range(1000000):
            pin = f"{i:06d}"
            text_to_hash = salt + pin
            hash_result = hashlib.md5(text_to_hash.encode()).hexdigest()
            
            if hash_result == target_b:
                end_time = time.time()
                print(f"\n Success! Target B -> Salt: {salt} | PIN: {pin}")
                print(f" Time taken: {round(end_time - start_time, 2)} seconds")
                return
                
    print("\n Attack finished. Hash not found.")

solve_part2()