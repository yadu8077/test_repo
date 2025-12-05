# reverse a number
# x = input()
# print(x[::-1])

#x= "elephant"
#print(x[0:3]) #select a spectific from a string

#x = "Elephant"
#print(x[3:])

#x= "Elephant"
#print(x[7:4:-1])

#x = "Elephant"
#print(x[::-2])

# x=436
# r =0
# while x !=0:
#     l = x%10
#     r = r*10 +l
#     x =  x//10
# print(r)


#print (5//2) #// is used to remove point (decimal) while division


#"check whether a number is palindrome or not"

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

