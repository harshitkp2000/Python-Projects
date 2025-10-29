# main.py

from service.product_service import (
    add_product, list_of_product, updateStock,
    deleteStock, totalValue, applyDiscount, lowStockWarning,createFoodProduct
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
    print("9. Exit")

   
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
        print("Exiting...")
        break
    else:
        print("Invalid option!")
