import math

shapes = []

def add_sphere():
    choice = input("Enter by (1) Radius or (2) Diameter: ")
    
    if choice == "1":
        r = float(input("Enter radius: "))
    elif choice == "2":
        d = float(input("Enter diameter: "))
        r = d / 2
    else:
        print("Invalid choice")
        return
    
    shapes.append(("sphere", r))
    print("Sphere added!\n")


def add_cone():
    choice = input("Enter radius by (1) Radius or (2) Diameter: ")
    
    if choice == "1":
        r = float(input("Enter radius: "))
    elif choice == "2":
        d = float(input("Enter diameter: "))
        r = d / 2
    else:
        print("Invalid choice")
        return
    
    h = float(input("Enter height: "))
    
    shapes.append(("cone", r, h))
    print("Cone added!\n")


def calculate_total_volume():
    total = 0
    
    for shape in shapes:
        if shape[0] == "sphere":
            r = shape[1]
            total += (4/3) * math.pi * r**3
        
        elif shape[0] == "cone":
            r = shape[1]
            h = shape[2]
            total += (1/3) * math.pi * r**2 * h
    
    print(f"\nTotal Volume = {total:.2f}\n")


# Main loop
while True:
    print("1. Add Sphere")
    print("2. Add Cone")
    print("3. Show Total Volume")
    print("4. Exit")
    
    choice = input("Choose option: ")
    
    if choice == "1":
        add_sphere()
    
    elif choice == "2":
        add_cone()
    
    elif choice == "3":
        calculate_total_volume()
    
    elif choice == "4":
        print("Exiting...")
        break
    
    else:
        print("Invalid choice\n")