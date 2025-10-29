
class Product:
    def __init__(self, name, stock, price, location, tag):
        self.name = name
        self.stock = stock
        self.price = price
        self.location = location
        self.tag = tag

    def value(self):
        
        return self.stock * self.price

    def describe(self):
      
        return f"Name: {self.name}, Stock: {self.stock}, Price: {self.price}, Location: {self.location}, Tag: {self.tag}"

    def __str__(self):
        return self.describe()
