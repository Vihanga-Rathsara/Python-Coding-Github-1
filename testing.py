#Smart Expense Tracker test-1
def Bill_total(expenses):
   total = 0
   item = []
   max_value = 0
   max_item = ""
   for key,value in expenses.items():
          total += value
          item.append(key)
          if max_value <= value:
             max_value = value
             max_item = key
   print(f"Max_Item = {max_item}:{max_value}")
   print(f"Items  = {item}")       
   print(f"Total_Price = {total}")


expenses = {}
while True:
    Category = input("Enter Your Category: ").lower().title()
    if Category == "Done":
        print(expenses)
        break
    else:
      while True:
        Bill = input("Enter Your Bill: ")
        if Bill.isdigit():
           if Category in expenses:
              expenses[Category] += int(Bill)
              print(expenses)
              break
           else:
              expenses[Category] = int(Bill)
              print(expenses)
              break
        elif Bill == "":
           break   
        else:
           print("Plz Enter Your Bill")

Bill_total(expenses)



    
    

         