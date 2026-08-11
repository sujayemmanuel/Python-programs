import math

def add(a,b):
        c=a+b
        print("The sum is ",c)
def sub(a,b):
        c=a-b
        print("The sifference is ",c)
def mul(a,b):
        c=a*b
        print("The product is ",c)
def quo(a,b):
        c=a/b
        print("The quotient is ",c)
def rem(a,b):
        c=a%b
        print("The reminder is ",c)
def powe(a,b):
        c=pow(a,b)
        print(a,"to the power ",b," is ",c )

print("1. ADD\n")
print("2. SUBTRACT\n")
print("3. MULTIPLY\n")
print("4. QUOTIENT\n")
print("5. REMINDER\n")
print("6. POWER\n")
print("7. EXIT\n")
z=int (input("Enter a choice: "))
while(z<=7 and  z>=1):
    
    if(z==7):
        break
    elif(z==1):
        m=int(input("Enter first number: "))
        n=int(input("Enter next number: "))
        add(m,n)
        z=int (input("Enter a choice: "))
    elif(z==2):
        m=int(input("Enter first number: "))
        n=int(input("Enter next number: "))
        sub(m,n)
        z=int (input("Enter a choice: "))
       
    elif(z==3):
        m=int(input("Enter first number: "))
        n=int(input("Enter next number: "))
        mul(m,n)
        z=int (input("Enter a choice: "))
      
    elif(z==4):
        m=int(input("Enter first number: "))
        n=int(input("Enter next number: "))
        quo(m,n)
        z=int (input("Enter a choice: "))
       
    elif(z==5):
        m=int(input("Enter first number: "))
        n=int(input("Enter next number: "))
        rem(m,n)
        z=int (input("Enter a choice: "))
        
    elif(z==6):
        m=int(input("Enter first number: "))
        n=int(input("Enter next number: "))
        powe(m,n)
        z=int (input("Enter a choice: "))
    
