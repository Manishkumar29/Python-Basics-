

#**You're preparing an order summary with customer names and their #total bill.
#Task:**
#• **Use two lists: one for names and one for bills.**
#• **Print: "[Name] paid ₹[amount]"**

names =["Manish","Rahul","Munna"]
bills=[50,70,150,85]
bill_pending=[752,1150,12000]

for name,bill in zip(names,bills):
    print(f"{name} paid {bill} rupees")


for name,bill,pending in zip(names,bills,bill_pending):
    print(f"{name} paid {bill} rupees and {pending} rupees pending")