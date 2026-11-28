customers = [
"Ahmed", "Sara", "Omar", "Mona",
"Ali", "Nour", "Youssef", "Hana",
"Khaled", "Mariam", "Hassan", "Laila"
]
scores = [
91, 45, 78, 66, 88, 30,
72, 95, 51, 60, 84, 39
]
risk_levels=[]
for name,s in  zip(customers,scores):
    if 85<=s<=100:
        risk_levels.append("High")
    elif 60<=s<=84:
         risk_levels.append("Medium")
    else:
         risk_levels.append("Low")
for name ,s,risk in zip(customers ,scores,risk_levels):
     print(f"the name : {name}  the score is {s}  ,the risk is {risk}")         
count_High=0
count_Medium=0
count_Low=0
for i in risk_levels:
     if i=="High":
          count_High+=1
     elif i=="Medium":
          count_Medium+=1
     else:
          count_Low+=1
print(f"high risk is : {count_High}")
print(f"Mediu risk is : {count_Medium}")
print(f"low risk is : {count_Low}")

number_customer=0
count=0
for j in scores:
     count+=j
avg_risk=count//len(customers)
print(f"Average score is : {avg_risk}")
lowst_score=scores[0]
high_score=scores[0]
best_customer=customers[0]
worst_customer=customers[0]
for name, s in zip(customers,scores):
     if s<lowst_score:
          lowst_score=s
          best_customer=name
     if s>high_score:
          high_score=s
          worst_customer=name
print(f"Best customer is : {best_customer} {lowst_score} and the Worst customers {worst_customer}  {high_score}")
while True:
     print("========== MENU ==========")
     print("1. Show All Customers")
     print("2. Search for a Customer")
     print("0. Exit")
     print("==========================")
     choise=input("please Enter your choice:")
     if choise=="1":
          for name ,s,risk in zip(customers,scores,risk_levels):


               print(f"{name} ,{s} ,{risk}")
               
     elif choise=="2":
          search_name=input("enter your name :")
          for name ,s,risk in zip(customers,scores,risk_levels):
               if name==search_name:
                    print(f"customer name is : {name} {s} {risk}")
                    break
          else:
                    print("the name is not found please try again :")
     elif choise=="0":
          print("good bye!")
          break
     else:
          print("Invalid choice!")                    
               
               




               
                    