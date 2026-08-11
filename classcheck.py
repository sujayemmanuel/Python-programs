a=b=c=0
class c1:
    def  c(s):
        c=a+b
        print(c)
class c2(c1):
    def c(s,f):
        if(f==1):
            super().c();
        else:
            c=a-b
            print(c)
        
            
class cal(c2):
    def c(s,b):
        print("hi")
        if(b==1):
            super().c(b);
     
        elif(b==2):
            super().c(b);
          
        else:
            print("Bye")

ob=cal()
a=int(input("Enter first number: "))
b=int(input("Enter second number"))
x=int(input("Enter 1 for add and 2 for sub: "))
ob.c(x)
