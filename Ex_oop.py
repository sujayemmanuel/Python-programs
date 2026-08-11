class Ex:
    """def __init__(s,x=10,y=10):
        s.a=x;
        s.b=y;
        """
    def set(s):
        s.a=int(input("Enter a value\n"));
        s.b=int(input("Enter a value\n"));

    def sum(m):
        
        m.c=m.a+m.b
        
    def dis(e):
        print(e.c)
    


ob=Ex()
ob.set();
ob.sum()
ob.dis()
