balance=1000.0
while True:
  print("\n=====SIMPLE BANKING SYSTEM=====")
  print("1.check Balance")
  print("2.Deposit Money")
  print("3.Withdraw Money")
  print("4.Exit")
  choice=input("Enter your choice:")
  if choice=="1":
    print("Your balance is: Rs.",balance)
  elif choice=="2":
    amount=flout(input("Enter deposit amount:"))
    if amount <=0:
      balance+=amount
      print("Deposit successful!")
      print("Updated balance:Rs.",balance)
    else:
      print("Enter a valid amount.")
  elif amount=="3":
    amount=float(input("Enter withdrawal amount:"))
    if amount <=0:
      print("Enter a valid amount.")
    elif amount <= amount
    print("Withdrawal successful!")
    print("Remaining balance:Rs.",balance)
  else:
    print("Insufficient balance!")
  elif choice=="4":
  print("Thank you for using our banking system!")
  break
else:
  print("Invalid choice.Please try again.")
