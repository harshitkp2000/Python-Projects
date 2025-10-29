from models.product import Product

class food_product(Product):                                       #Inheritance
    def __init__(self,name,stock,price,location,tag,expiry_data):

        super().__init__(name, stock, price, location, tag)        #constructor chaining
        self.expiry_data = expiry_data
    
    def describe(self):
        return f"[Food Product] {super( ).describe()}, Expiry Date :{self.expiry_data}"