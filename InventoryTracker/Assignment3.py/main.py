# main.py
import numpy as np
from service.product_service import (
    add_product, list_of_product, updateStock,
    deleteStock, totalValue, applyDiscount, lowStockWarning,createFoodProduct,products
)

while True:
   
    print("1. List Products")
    print("2. Add Product")
    print("3. Update Stock")
    print("4. Delete Product")
    print("5. Get Total Value")
    print("6. Apply Discount")
    print("7. Low Stock Warning")
    print("8. Add Food Product ")
    print("9. Stats report")
    print("10. Exit")

   
    #Exception handling for the wrong input
    try:

        num = int(input("Select the option: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if num == 1:
        list_of_product()
    elif num == 2:
        name = input("Enter Name: ")
        stock = int(input("Enter Stock: "))
        price = int(input("Enter Price: "))
        location = input("Enter Location: ")
        tag = input("Enter Tag: ")
        add_product(name, stock, price, location, tag)
    elif num == 3:
        name = input("Enter Name for updating stock: ")
        stock = int(input("Enter Updated Stock: "))
        update_stock(name, stock)
    elif num == 4:
        name = input("Enter Name to delete: ")
        delete_product(name)
    elif num == 5:
        print(total_value())
    elif num == 6:
        tag = input("Enter Tag: ")
        discount = int(input("Enter Discount %: "))
        print(apply_discount(tag, discount))
    elif num == 7:
        low_stock_warning()
    elif num == 8:
       createFoodProduct()   
    elif num == 9:
        prices = np.array([p.price for p in products])
        stocks = np.array([p.stock for p in products])
        print("\n\n")
        print("1. Average Price")
        print("2. Most Expensive Item")
        print("3. Total stock count")
        print("4. Value per product")
        print("5. Tag-based stats")
        
        try:
            num1 = int(input("Select the option: "))
        except ValueError:
            print("Invalid Input")
        if num1 == 1:
            avg_price = np.mean(prices)
            print(f"\n Average Price of Items: {avg_price}")

        elif num1 == 2:
            max_price = np.max(prices)
            print(f"\n Most Expensive Item Price: {max_price}")

        elif num1 == 3:
            total_stock = np.sum(stocks)
            print(f"\n Total Count of All Items in Stock: {total_stock}")

        elif num1 == 4:
            print("\n Total Inventory Value per Product:")
            for p in products:
                value = p.price * p.stock
                print(f" - {p.name}: ₹{value}")

        elif num1 == 5:
            tag = input("Enter Tag to filter stats: ").lower()
            tag_products = [p for p in products if p.tag.lower() == tag]

            if not tag_products:
                print(f"No products found with tag '{tag}'")
            else:
                tag_prices = np.array([p.price for p in tag_products])
                tag_values = np.array([p.price * p.stock for p in tag_products])

                print(f"\n Stats for Tag: {tag} ")
                print(f"Average Price: {np.mean(tag_prices)}")
                print(f"Total Inventory Value: {np.sum(tag_values)}")

        else:
            print(" Invalid Stats Option Selected.")
    elif num == 10:
        print("Exiting...")
        break
    else:
        print("Invalid option!")