mobilenumber=int(input("Enter mobile number:"))


print("available plans")

print("1.₹199 - 28 days plan")

print("2.₹299 - 36 daysa plan")

print("3.₹699 - 78 days plan")

choice=int(input("enter any choice (1-3)"))

if choice == 1:

   amount=199
   validity=28

elif choice ==2:

   amount=299
   validity=36


elif choice ==3:

   amount=699
   validity=78

else:

   print("invalid plan")


print("MOBILE NUMBER:",mobilenumber)
print("Amountpaid:",amount)
print("VALIDITY:",validity)
print("THANK YOU")