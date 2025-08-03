import random
import string 
random.seed()
print("Password Gen, A : 8 digits , B : 12 digits, C : 4 Digits, D : 16 digits")
choice = input("Choice : ")
if choice == "A":
   list = string.ascii_letters + string.digits + string.punctuation

   length = 8
   pw = "".join(random.sample(list, length))
   print(pw)
    
   
elif choice == "B":
   list = string.ascii_letters + string.digits + string.punctuation
   length = 12
   pw = "".join(random.sample(list,length))
   print(pw)
   
elif choice == "C":
   list = string.digits + string.ascii_letters + string.punctuation
   length = 4
   pw = "".join(random.sample(list,length))
   print(pw)
else :
 print("You havent choose anything .")
   
