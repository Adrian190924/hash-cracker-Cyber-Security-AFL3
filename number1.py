import hashlib

def solve_part1():
    target_a = "0110b96270248f746ecca06f1ce09746"
    print("Running Attack #1: Plain Brute-force...")

    for i in range(1000000):
        pin = f"{i:06d}" # Formats the number with leading zeros (e.g., 000123)
        hash_result = hashlib.md5(pin.encode()).hexdigest()
        
        if hash_result == target_a:
            print(f"Success! Target A PIN is: {pin}")
            return # Stops the script once found

solve_part1()