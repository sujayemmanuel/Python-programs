import time
def countdown(t):
    while t>=0:
        mins,secs=divmod(t,60)
        timer='{:20d}:{:20d}'.format(mins,secs)
        print(timer,end='\r')
        time.sleep(1)
        t-=1
        print('\n')
t=int(input("Enter countdown time in seconds: "))
countdown(t)
