name=input("Enter your name: ")
product=input("Enter the product name: ")
days=int(input("Enter the number of days since delivered: "))
print("\n Return Details:")
print("\n Customer Name: ",name)
print("\n Product Name: ",product) 
print("\n Days since delivered: ",days)
if days>=0 and days<=7: 
    print("\n product is eligible for return")
else:
    print("\n product is not eligible for return")