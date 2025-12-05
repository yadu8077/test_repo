x=int(input())
a=x
r =0
while x!= 0:
    l=x%10
    r=r*10+l
    x=x//10
if a==r:
    print("Palindrome")
else:
    print("Not Palindrome")