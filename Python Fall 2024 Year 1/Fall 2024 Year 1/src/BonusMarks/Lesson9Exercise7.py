#Baha Imran
#100976804

# Prompt user to enter SIN
sin = input("Enter a Social Insurance Number (SIN) in the format ddd-dd-dddd: ")

# Split the input by hyphens
parts = sin.split('-')

# Check if we have exactly three parts and if each part has the correct number of digits
if len(parts) == 3 and parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit() and \
    len(parts[0]) == 3 and len(parts[1]) == 2 and len(parts[2]) == 4:
    print("Valid SIN")
else:
    print("Invalid SIN")