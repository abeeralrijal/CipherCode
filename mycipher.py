import sys

def main():
    if len(sys.argv) < 2:
        sys.exit(1)
        
    shift_amount = int(sys.argv[1]) % 26
    message = sys.stdin.read()
    filtered_chars = [char.upper() for char in message if char.isalpha()]
    
    encrypted_chars = []
    for char in filtered_chars:
        new_char = chr((ord(char) - 65 + shift_amount) % 26 + 65)
        encrypted_chars.append(new_char)
        
    block = ""
    line = []
    
    for char in encrypted_chars:
        block += char
        if len(block) == 5:
            line.append(block)
            block = ""
            
            if len(line) == 10:
                print(" ".join(line))
                line = []
                
    if block:
        line.append(block)
    if line:
        print(" ".join(line))

if __name__ == "__main__":
    main()