                       # While Loop---------
a=5
i=1
while i<=10:
    print(i*a)
    i+=1
                      # 1. Pass-----------
a=2
i=1
while i<=10:
 pass              # It is executing but nothing display in output______

                      # 2. Continue----------
a=10
i=1
while i<=10:
    i+=1
    if(a==i):
     continue
    print(a*i)