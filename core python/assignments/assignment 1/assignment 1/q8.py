#T = TOTAL NO OF DAYS,Y=NO,OF YRS,W = NO.OF WEEKS,D = NO.OF DAYS,R= REMAINING DAYS
T=int(input('enter total days'))
# T = 1200
# y = print(T/365)
# R = print(T%365) 

# W = print(R/7)
# D = print(R%7)

# Y = T/365
Y = T//365
R = T%365
W = R/7
D = R%7

print('YEARS:',Y)
print('WEEKSS:',W)
print('DAYS:',D)