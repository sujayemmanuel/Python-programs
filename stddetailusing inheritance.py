sname=dob=scname=fname=mname=foccu=moccu="one"
age=sslcmark=hscmark=0
class student:
    def detail(s):
        s.sname=input("Enter student name: ")
        s.dob=input("Enter your date of birth: ")
        s.age=input("Enter your age: ")
        super().detail()
class stuaca:
    def detail(s):
        s.scname=input("Enter your school name: ")
        s.sslcmark=input("Enter your 10th mark: ")
        s.hscmark=input("Enter your 12th mark: ")
        super().detail()
class parents:
    def detail(s):
        s.fname=input("Enter father's name: ")
        s.foccu=input("Enter father's occupation: ")
        s.mname=input("Enter mother's name: ")
        s.moccu=input("Enter mother's occupation: ")
       
class inpt(student,stuaca,parents):
    def detail(s):
        super().detail()
class output(inpt):
    def out(s):
        print("hi")
        super().detail()
        print("______________________________________________________________\n")
        print(s.sname)
        print(s.dob)
        print(s.age)
        print(s.fname)
        print(s.mname)
        print(s.foccu)
        print(s.moccu)
        print(s.scname)
        print(s.sslcmark)
        print(s.hscmark)
ob=output()
ob.out()
