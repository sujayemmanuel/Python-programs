a=int(input("Enter a number:"))
s=0
while(a!=0):
    b=a%10
    s=s*10+b
    a=a//10
print(s)
