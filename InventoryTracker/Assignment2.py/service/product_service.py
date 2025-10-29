from models.product import Product
from models.food_product import food_product


products = []
def lowStockWarning():
    for i in products:
        if i.stock<5:
            print(f"({i.name} is about to finish.Only {i.stock} are left)")
        else:
            print(f"({i.name} is {i.stock} more in stock)")

def add_product(name, stock, price, location, tag):
    product = Product(name, stock, price, location, tag)
    products.append(product)
    print("Product added successfully!")


def list_of_product():
    if not products:
        print("No products available.")
    else:
        print("\n--- Product List ---")
        for p in products:
            print(p)

def updateStock(name,stock):
    for i in products:
        if name.lower() == i.name.lower():
            i.stock = stock
            print("Stock Updated\n\n")
            break
        else:
            print("Product Not Available")

def deleteStock(name):
    for i in products:
        if name.lower() == i.name.lower():
            products.remove(i)
            print("Product Deleted\n\n")
        else:
            print("Product Not Available")

def totalValue():
    totalValueList = []
    for i in products:
        value = i.stock * i.price
        totalValueList.append({
            "name": i.name,
            "total_value": value
        })
    return totalValueList

def applyDiscount(tag,discount):
    discountItems = []
    for i in products:
        if tag.lower() == i.tag.lower():
            i.price = i.price - ((i.price*discount)/100)
            discountItems.append({  "name": i.name,
            "updated Price": i.price})
        
    return discountItems


def createFoodProduct():
        name = input("Enter Food Product Name: ")
        stock = int(input("Enter Stock: "))
        price = int(input("Enter Price: "))
        location = input("Enter Location: ")
        tag = input("Enter Tag: ")
        expiry = input("Enter Expiry Date: ")
        fp = food_product(name, stock, price, location, tag, expiry)
        products.append(fp)
        print(fp.describe())                                            #polymorphism