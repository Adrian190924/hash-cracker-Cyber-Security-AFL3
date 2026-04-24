import hashlib
import os

def solve_part4():
    target_d = "0110b96270248f746ecca06f1ce09746"
    filename = "pinlist.txt"
    print(f"Running Attack #4: Dictionary attack using {filename}...")

    # Check if the file actually exists in the folder
    if not os.path.exists(filename):
        print(f"Error: Could not find {filename}. Make sure it is in the same folder as this script.")
        return

    # Open the wordlist and test each line
    with open(filename, "r") as file:
        for line in file:
            # .strip() removes any hidden newline characters (\n) or spaces
            pin = line.strip() 
            
            hash_result = hashlib.md5(pin.encode()).hexdigest()
            
            if hash_result == target_d:
                print(f"Success! Target D PIN found in dictionary: {pin}")
                return
                
    print("Attack finished. Target hash was not found in the wordlist.")

solve_part4()