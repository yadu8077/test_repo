# x = int(input("Enter a number
# sum = 0
# for i in range(x):
#     if x % i == 0:

x =  int(input("Enter a number"))
s=0
for i in range(1, (x//2)+1):
    if x%i ==0:
        s=s+i
if s==x:
    print("Pefect")
else:
    print("Not Pefect")