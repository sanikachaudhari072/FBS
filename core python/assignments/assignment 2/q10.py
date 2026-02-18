n = int(input("3-digit number:"))
rev = (n%10)*100 + ((n//10)%10)*1 +n//100
print("Reverse=",rev)