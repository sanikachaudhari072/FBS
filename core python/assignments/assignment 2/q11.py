amt = int(input("Amount:"))
for i in [500,200,100,50,20,10]:
    print(i,"=",amt//i)
    amt %=i