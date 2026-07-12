class Book:
    def __init__(self , title, author, pages ):
        self.title = title
        self.author = author
        self.pages = pages
    def description1(self):
        print( f"This Book is an amazing book by the great author {self.author} called {self.title} and it has some great characters and good plot   .")
    def description2(self):
        print( f"This Book is an amazing book by the great author {self.author} called {self.title} and it has some great characters and good plot   .")

class ProductA:
    def __init__(self ,name,price,quantity):
        self.name=name
        self._price=price
        self.__quantity=quantity
 
    @property
    def sell1(self):
        return self.__quantity
    
    @sell1.setter
    def sell1(self,purchase1):
            if purchase1>=self.__quantity:
                print("Insefficient book to sell")
            else :
              self.__quantity -=purchase1 

    #def restock1(self, amount):
        #if amount > 0:
            #self.__quantity += amount
            #print(f" {self.__quantity} Books Restocked successfully! \n")
        #else:
           # print("Restock amount must be greater than 0.")

    def description3(self):
       return f"|Book name: {self.name}   |Price: {self._price}   |Quantity: {self.__quantity}"  
    

class ProductB:
    
    def __init__(self ,name2,price2,quantity2):
        self.name=name2
        self._price=price2
        self.__quantity=quantity2
    @property
    def quantity(self):
        return self.__quantity
    @quantity.setter    
    def sell(self,purchase2):
            if purchase2>=self.__quantity:
                print("Insefficient book to sell")
            else :
              self.__quantity -=purchase2 
    def description4(self):
       return f"|Book name: {self.name}   |Price: {self._price}   |Quantity: {self.__quantity}" 
    
A=ProductA ("Inferno",500 , 10)
Dan_Brown1=Book("Inferno","Dan_Brown",642) 
Dan_Brown1.description1()


A.sell1=7
print (f"\nwhat is left after the sell is \n", A.description3(),"\n")
#A.restock1=5
#print(f"Current Stock: {A.sell1}\n")


B=ProductB ("Lost Symbol",800 , 20)
Dan_Brown2=Book("Lost Symbol","Dan_Brown",500 )
Dan_Brown2.description2()
B.sell=10   
print (f"\nwhat is left after the sell is \n", B.description4())




