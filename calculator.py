class A:
    def addition(a,b):
        return a+b
    
    def subtraction(a,b):
        return a-b
    
    def multiplication(a,b):
        return a*b
    
    def divition(a,b):
        return a/b if b != 0  else "error"
    
    print("choose a number")
    print("1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. divition")
    
    
    choise= (input("enter your choise (1,2,3,4):"))
     
    if choise in('1','2','3','4'):
       num_1=float(input("enter first number"))
       num_2=float(input("enter second number"))

       if choise == '1':
           print("result", addition(num_1,num_2))

       elif choise == '2':
           print("result", subtraction(num_1,num_2))    
       
       elif choise == '3':
           print("result", multiplication(num_1,num_2))

       elif choise == '4':
           print("result", divition(num_1,num_2))    

    else:
        print("invalid choise")     