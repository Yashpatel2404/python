class calculator:
    def __init__(self,a,b):
        self.__b="b"
    
    def add(self):
        return self.__a +self.__b
    
    def sub(self):
        return self.__a -self.__b
    
    def mul(self):
        return self.__a *self.__b
    
    def div(self):
        if self.b !=0:
           return self.__a /self.__b
        else:
          return "cannot divide by zero"
        
        calc=calculator(10,5)
        print("a",calc._a)
        print("Adition",calc.add())