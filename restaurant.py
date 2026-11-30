print("====================================")
print("     MULTI-CUISINE RESTAURANT       ")
print("====================================")

total = 0
while True:
    print("\nMAIN MENU")
    print("a) Starters")
    print("b) Main Course")
    print("c) Desserts")
    print("d) Exit")

    choice = input("Enter your choice: ")

    if choice == 'a':
        print("\nSTARTERS")
        print("1. Veg")
        print("2. Non-Veg")

        v = input("Enter your choice: ")

        if v == '1':
            print("\nVEG STARTERS")
            print("1. Paneer Tikka - Rs.180")
            print("2. Veg Spring Roll - Rs.150")
            print("3. French Fries - Rs.120")

            item = input("Enter item number: ")

            if item == '1':
                name = "Paneer Tikka"
                price = 180
            elif item == '2':
                name = "Veg Spring Roll"
                price = 150
            elif item == '3':
                name = "French Fries"
                price = 120
            else:
                print("Invalid choice")
                continue

        elif v == '2':
            print("\nNON-VEG STARTERS")
            print("1. Chicken Tikka - Rs.220")
            print("2. Chicken Lollipop - Rs.250")
            print("3. Fish Finger - Rs.240")

            item = input("Enter item number: ")

            if item == '1':
                name = "Chicken Tikka"
                price = 220
            elif item == '2':
                name = "Chicken Lollipop"
                price = 250
            elif item == '3':
                name = "Fish Finger"
                price = 240
            else:
                print("Invalid choice")
                continue

        else:
            print("Invalid choice")
            continue

    elif choice == 'b':
        print("\nMAIN COURSE")
        print("1. Veg")
        print("2. Non-Veg")

        v = input("Enter your choice: ")

        if v == '1':
            print("\nVEG MAIN COURSE")
            print("1. Paneer Butter Masala - Rs.250")
            print("2. Veg Biryani - Rs.220")
            print("3. Dal Makhani - Rs.180")

            item = input("Enter item number: ")

            if item == '1':
                name = "Paneer Butter Masala"
                price = 250
            elif item == '2':
                name = "Veg Biryani"
                price = 220
            elif item == '3':
                name = "Dal Makhani"
                price = 180
            else:
                print("Invalid choice")
                continue

        elif v == '2':
            print("\nNON-VEG MAIN COURSE")
            print("1. Chicken Biryani - Rs.280")
            print("2. Butter Chicken - Rs.300")
            print("3. Chicken Curry - Rs.270")

            item = input("Enter item number: ")

            if item == '1':
                name = "Chicken Biryani"
                price = 280
            elif item == '2':
                name = "Butter Chicken"
                price = 300
            elif item == '3':
                name = "Chicken Curry"
                price = 270
            else:
                print("Invalid choice")
                continue

        else:
            print("Invalid choice")
            continue
            
    elif choice == 'c':
        print("\nDESSERTS")
        print("1. Gulab Jamun - Rs.100")
        print("2. Rasmalai - Rs.120")
        print("3. Ice Cream - Rs.90")

        item = input("Enter item number: ")

        if item == '1':
            name = "Gulab Jamun"
            price = 100
        elif item == '2':
            name = "Rasmalai"
            price = 120
        elif item == '3':
            name = "Ice Cream"
            price = 90
        else:
            print("Invalid choice")
            continue

    elif choice == 'd':
        break

    else:
        print("Invalid choice")
        continue

    quantity = int(input("Enter quantity (number of plates): "))

    amount = price * quantity
    total = total + amount

    print("You ordered", quantity, "plate(s) of", name)
    print("Amount = Rs.", amount)

    more = input("Do you want to order more (Yes/No): ")

    if more=="no":
        break

gst = total * 14.5 / 100
final_amount = total + gst

print("\n====================================")
print("              BILL                  ")
print("====================================")
print("Total Amount       : Rs.", total)
print("GST (14.5%)        : Rs. ",round(gst,2))
print("Total Amount Payable: Rs.", round(final_amount, 2))
print("====================================")
print("       THANK YOU! VISIT AGAIN       ")
print("====================================")