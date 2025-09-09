

cart_items = []  
cart_prices = []  
print("\n========== Welcome to Swaraj MensClothing ============")

while True:
    print("\n=== Main Menu ===")
    print("1. Shirts")
    print("2. Pants")
    print("3. Combos")
    print("4. Generate Bill & Exit")

    choice = input("Enter your choice (1-4): ")

    # ----- Shirts -----
    if choice == "1":
        while True:
            print("\n--- Shirts Menu ---")
            print("1. T-Shirt - ₹500")
            print("2. Shirt   - ₹800")
            print("3. Kurta   - ₹700")
            print("4. Go Back")

            sub_choice = input("Select an option: ")

            if sub_choice == "1":
                cart_items.append("T-Shirt")
                cart_prices.append(500)
                print("T-Shirt added to cart")
            elif sub_choice == "2":
                cart_items.append("Shirt")
                cart_prices.append(800)
                print("Shirt added to cart")
            elif sub_choice == "3":
                cart_items.append("Kurta")
                cart_prices.append(700)
                print("Kurta added to cart")
            elif sub_choice == "4":
                break
            else:
                print("Invalid option, try again.")

    # ----- Pants -----
    elif choice == "2":
        while True:
            print("\n--- Pants Menu ---")
            print("1. Jeans     - ₹1200")
            print("2. Trousers  - ₹1000")
            print("3. Cargo     - ₹900")
            print("4. Lycra     - ₹1100")
            print("5. Go Back")

            sub_choice = input("Select an option: ")

            if sub_choice == "1":
                cart_items.append("Jeans")
                cart_prices.append(1200)
                print("Jeans added to cart")
            elif sub_choice == "2":
                cart_items.append("Trousers")
                cart_prices.append(1000)
                print("Trousers added to cart")
            elif sub_choice == "3":
                cart_items.append("Cargo")
                cart_prices.append(900)
                print("Cargo added to cart")
            elif sub_choice == "4":
                cart_items.append("Lycra")
                cart_prices.append(1100)
                print("Lycra added to cart")
            elif sub_choice == "5":
                break
            else:
                print("Invalid option, try again.")

    # ----- Combos -----
    elif choice == "3":
        while True:
            print("\n--- Combo Menu ---")
            print("1. 1 T-Shirt + 1 Pant    - ₹1500")
            print("2. 3 T-Shirts            - ₹1400")
            print("3. 2 Jeans               - ₹2000")
            print("4. 1 Shirt + 1 Trouser   - ₹1600")
            print("5. Go Back")

            sub_choice = input("Select an option: ")

            if sub_choice == "1":
                cart_items.append("1 T-Shirt + 1 Pant")
                cart_prices.append(1500)
                print("Combo added to cart")
            elif sub_choice == "2":
                cart_items.append("3 T-Shirts")
                cart_prices.append(1400)
                print("Combo added to cart")
            elif sub_choice == "3":
                cart_items.append("2 Jeans")
                cart_prices.append(2000)
                print("Combo added to cart")
            elif sub_choice == "4":
                cart_items.append("1 Shirt + 1 Trouser")
                cart_prices.append(1600)
                print("Combo added to cart")
            elif sub_choice == "5":
                break
            else:
                print("Invalid option, try again.")

    # ----- Generate Bill -----
    elif choice == "4":
        print("\n======= Final Bill =======")
        total = 0
        for i in range(len(cart_items)):
            print(f"{i+1}. {cart_items[i]} - ₹{cart_prices[i]}")
            total += cart_prices[i]
        print("--------------------------")
        print(f"Total Amount: ₹{total}")
        print("==========================")
        print("Thank you for shopping..! Visit again..!")
        break

    else:
        print("Invalid choice, try again.")
