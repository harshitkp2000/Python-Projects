class Product:
    def __init__(self, name, stock, price, location, tag):
        self.name = name
        self.stock = stock
        self.price = price
        self.location = location
        self.tag = tag

    def __str__(self):
        return f"(Name: {self.name}, Stock: {self.stock}, Price: {self.price}, Location: {self.location}, Tag: {self.tag})"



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

def deleteStock(name):
    for i in products:
        if name.lower() == i.name.lower():
            products.remove(i)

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


while True:
        print("\n\n")
        print("1.List of Products")
        print("2.Add Product")
        print("3.Update Stock")
        print("4.Delete Product")
        print("5.Get total value of all products in stock")
        print("6.Apply Discount")
        print("7.Low Stock Update")
        print("8.Exit")
        
        #Exception handling for the wrong input
        try:

            num = int(input("Select the option: "))
        except ValueError:
            print("Please enter a valid number!")
            continue


        if num == 1:
       elif num == 2:
            name = input("Enter Name ") 
            stock = int(input("Enter Stock "))
            price = int(input("Enter Price "))
            location = input("Enter Location ")
            tag = input("Enter Tag ")
            add_product(name,stock,price,location,tag)
        elif num == 3:
            name = input("Enter Name for updating stock ")
            stock = int(input("Enter Updated Stock "))
            updateStock(name,stock)
        elif num == 4:
            name = input("Enter Name to delete the product from the list ")
            deleteStock(name)
        elif num == 5:
            print(totalValue())
        elif num == 6:
            tag = input("Enter Tag of product ")
            discount = int(input("Enter the discount to apply on tag "))
            print(applyDiscount(tag,discount))
        elif num == 7:
            lowStockWarning()
        elif num == 8:
            print("Exiting...")
            break
        else:
            print("Invalid Number")
